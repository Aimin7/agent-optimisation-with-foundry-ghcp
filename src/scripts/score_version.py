#!/usr/bin/env python3
"""Score one pinned agent version on the testing questions with the locked scorecard.

Usage:
    python src/scripts/score_version.py --version 1 --name brk330-v1-<stamp>-r1

Creates a Foundry evaluation and one run that sends every testing question to
contoso-travel at exactly --version, scores each answer with the scorecard named
in src/agent/eval.yaml, waits for the run to finish, and prints a JSON line with
eval_id and run_id. Billable.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
EVAL_CONFIG = REPO_ROOT / "src" / "agent" / "eval.yaml"
TERMINAL = {"completed", "failed", "canceled", "cancelled"}


def azd_value(name: str) -> str | None:
    result = subprocess.run(["azd", "env", "get-value", name], capture_output=True, text=True, check=False)
    value = result.stdout.strip()
    return value if result.returncode == 0 and value else None


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--version", required=True, help="Agent version to pin.")
    parser.add_argument("--name", required=True, help="Evaluation and run name.")
    parser.add_argument("--poll-seconds", type=int, default=15)
    parser.add_argument("--timeout-minutes", type=int, default=60)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    settings = yaml.safe_load(EVAL_CONFIG.read_text(encoding="utf-8"))
    agent_name = settings["agent"]["name"]
    judge = settings["options"]["eval_model"]
    evaluator = settings["evaluators"][0]
    dataset_path = (EVAL_CONFIG.parent / settings["dataset"]["local_uri"]).resolve()
    rows = [json.loads(line) for line in dataset_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    rows = rows[: settings.get("max_samples") or settings["options"].get("max_samples") or len(rows)]

    from azure.ai.projects import AIProjectClient
    from azure.identity import AzureCliCredential

    endpoint = os.getenv("FOUNDRY_PROJECT_ENDPOINT") or azd_value("FOUNDRY_PROJECT_ENDPOINT")
    if not endpoint:
        raise SystemExit("Select the session azd environment first.")

    with AzureCliCredential() as credential, AIProjectClient(endpoint=endpoint, credential=credential) as project:
        client = project.get_openai_client()
        evaluation = client.evals.create(
            name=args.name,
            data_source_config={
                "type": "custom",
                "item_schema": {
                    "type": "object",
                    "properties": {key: {"type": "string"} for key in rows[0]},
                    "required": ["query"],
                },
                "include_sample_schema": True,
            },
            testing_criteria=[
                {
                    "type": "azure_ai_evaluator",
                    "name": evaluator["name"],
                    "evaluator_name": evaluator["name"],
                    "evaluator_version": str(evaluator["version"]),
                    "initialization_parameters": {"model": judge},
                    "data_mapping": {"query": "{{item.query}}", "response": "{{sample.output_items}}"},
                }
            ],
        )
        run = client.evals.runs.create(
            eval_id=evaluation.id,
            name=args.name,
            data_source={
                "type": "azure_ai_target_completions",
                "source": {"type": "file_content", "content": [{"item": row} for row in rows]},
                "input_messages": {
                    "type": "template",
                    "template": [
                        {"type": "message", "role": "user", "content": {"type": "input_text", "text": "{{item.query}}"}}
                    ],
                },
                "target": {"type": "azure_ai_agent", "name": agent_name, "version": args.version},
            },
        )
        print(f"Eval: {evaluation.id}\nRun:  {run.id}", file=sys.stderr, flush=True)

        deadline = time.monotonic() + args.timeout_minutes * 60
        while run.status not in TERMINAL:
            if time.monotonic() > deadline:
                raise SystemExit(f"Run {run.id} did not finish in {args.timeout_minutes} minutes.")
            time.sleep(args.poll_seconds)
            run = client.evals.runs.retrieve(run_id=run.id, eval_id=evaluation.id)
            counts = run.result_counts
            done = f" ({counts.passed} passed, {counts.failed} failed, {counts.errored} errored)" if counts else ""
            print(f"Run status: {run.status}{done}", file=sys.stderr, flush=True)

    if run.status != "completed":
        raise SystemExit(f"Run {run.id} ended with status {run.status}: {getattr(run, 'error', None)}")
    print(json.dumps({"eval_id": evaluation.id, "run_id": run.id, "report_url": getattr(run, "report_url", None)}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
