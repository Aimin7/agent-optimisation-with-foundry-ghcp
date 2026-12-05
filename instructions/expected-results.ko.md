# 예상 실습 기록: Azure 미실행

> [!WARNING]
> **이 문서는 예측입니다. 실제 실행 기록이 아닙니다.**
> Azure 리소스는 하나도 만들지 않았습니다. 실제로 실행한 것은 0단계(로컬 검사)뿐입니다.
> 1~12단계의 출력과 수치는 모두 아래 근거를 바탕으로 **예측한 값**입니다.
> 실제로 실행하면 다른 값이 나옵니다. 이 문서의 수치를 실제 결과로 인용하지 마세요.

- 표기: 🟢 **실제**(이 컴퓨터에서 실행함) · 🔮 **예측**(실행하지 않음)
- 환경: 없음. 이름은 자리표시자 `contoso-travel-NNNNNN`으로 표기합니다.
- 계획한 지역: East US 2 · 작성일: 2026-12-05
- 셸: **bash/zsh(macOS)**. README에는 같은 단계가 bash(`.sh`)와 PowerShell(`.ps1`) 두 가지로 적혀 있습니다. 이 기록은 `# zsh/bash` 명령만 따르며 PowerShell 명령은 다루지 않습니다.
- 따라간 가이드: [README.ko.md](README.ko.md)

## 예측 근거

| 근거 | 쓰인 곳 |
|---|---|
| [README.ko.md](README.ko.md)의 각 단계 설명과 예상 메시지 | 각 단계의 예상 출력 |
| [docs/session-experiment.md](../docs/session-experiment.md)의 .NET 파일럿 A·B(2026-12-02) | 점수, 95% 구간, 판정, 소요 시간 |
| 같은 문서의 Python 실행(2026-11-30) | Insights 발견 사항 개수, 파인튜닝 검토 결과 |
| 스크립트 소스([`scripts/`](../scripts/), [`src/scripts/_lib/Climb.cs`](../src/scripts/_lib/Climb.cs)) | 출력 형식, 판정 규칙 |
| [`data/scorecard.json`](../data/scorecard.json) | 평가 항목 8개, 통과 기준값 0.7 |

참고 실행은 두 파일럿뿐이므로 예측의 불확실성이 큽니다. 두 파일럿의 결과가 갈린 걸음은 **"상승 또는 보합"**처럼 갈린 대로 적었습니다.

## 상태

| 막 | 단계 | 한 일 | 결과 | 상태 |
|---|---|---|---|---|
| 0 | 시작하기 전에 | 로컬 도구 확인 | `--quick`: READY · 전체 검사: 빌드 통과, PowerShell 스크립트 테스트 24개만 실패(`pwsh` 없음, bash 실습과 무관) | 🟢 ✅ |
| 1 | 1 | 셋업 | v1 배포, 포털 URL 출력 | 🔮 미실행 |
| 1 | 2 | 배포 확인 | `READY for rg-contoso-travel-NNNNNN` | 🔮 미실행 |
| 1 | — | 포털 사용해 보기 | BLOCK 차단, EVIDENCE 환급 가능, HERO 모의 예약, ACCESS 일부 완료 | 🔮 미실행 |
| 2 | 3 | 탐색 질문 36개 × 3회 | 답변 108개 | 🔮 미실행 |
| 2 | 4 | Insights | 발견 사항 6~8개 | 🔮 미실행 |
| 3 | 5 | 스코어카드 | 고정 스코어카드 등록, 초안 생성 | 🔮 미실행 |
| 3 | 6 | v1 채점 | 평균 0.61~0.67 | 🔮 미실행 |
| 3 | 7 | v2(Model Router) | 평균 0.77~0.79, 상승 또는 보합 | 🔮 미실행 |
| 3 | 7b | v2-quality(선택) | 이 예측에서는 건너뜀 | ⏭️ |
| 3 | 8 | v2-alt(파인튜닝) | 점수는 예측하지 않음(참고 실행에서 완료된 적 없음) | 🔮 미실행 |
| 3 | 9 | 비교 | 클라이밍 표, 계단 차트 | 🔮 미실행 |
| 4 | 10 | 옵티마이저 1라운드 → v3 | 평균 0.81~0.86 | 🔮 미실행 |
| 4 | 10-7 | 툴셋 2 → v3-tools | 평균 0.86~0.87 | 🔮 미실행 |
| 4 | 10-8 | 옵티마이저 2라운드 → v4 | 평균 0.86~0.90, 보합 | 🔮 미실행 |
| — | 12 | 정리 | 약 1시간, limited success 가능성 높음 | 🔮 미실행 |

## 예상 클라이밍

🔮 모든 값이 예측입니다. 범위는 파일럿 A와 B의 값입니다. 답변당 비용은 근거가 없어 예측하지 않았습니다.

| 시도 | 출발 | 바뀐 한 가지 | 예상 평균 | 최고 버전 대비 예상 차이 [95% 구간] | 예상 판정 | 정책 |
|---|---|---|---:|---|---|---|
| v1 | — | 첫날 지침, `gpt-5.4`, 툴셋 1 | 0.61~0.67 | — | start | — |
| v2 | v1 | 모델: Model Router(Balanced) | 0.77~0.79 | A +0.18 [+0.04, +0.32] · B +0.09 [-0.04, +0.22] | 상승 또는 보합 | 유지 |
| v3 | 최고 버전 | 지침: 옵티마이저 1라운드 | 0.81~0.86 | A(v2에서) +0.03 [-0.02, +0.08] · B(v1에서) +0.18 [+0.08, +0.30] | v1에서 출발하면 상승, v2에서 출발하면 보합 가능성이 높음 | 유지 |
| v3-tools | v3 | 도구: 툴셋 2 | 0.86~0.87 | A +0.07 [+0.01, +0.13] · B +0.01 [-0.09, +0.08] | 상승 또는 보합 | 유지 |
| v4 | 최고 버전 | 지침: 옵티마이저 2라운드 | 0.86~0.90 | A +0.00 [-0.05, +0.06] · B +0.04 [-0.02, +0.10] | 보합 | 유지 |

**예상 결말:** v3 또는 v3-tools에서 클라이밍이 끝나고, v1보다 약 +0.18~+0.25 높습니다. 네 걸음 중 1~2걸음이 노이즈를 넘어 상승하고, 2라운드에서는 평탄해질 것으로 예상합니다. 정책 평가 항목은 모든 걸음에서 유지되고 개선 폭이 가장 클 것으로 예상합니다.

| 평가 항목(1~5) | v1 예상 | 최종 최고 버전 예상 |
|---|---:|---:|
| `policy_decision` | 2.6 | 3.7~3.9 |
| `checks_before_recommending` | 2.5~2.9 | 4.1~4.6 |

## 단계별 기록

### 0단계. 시작하기 전에: 로컬 도구 확인 🟢 실제

**실행한 명령:**

```bash
# zsh/bash
./scripts/01-validate.sh --quick
```

**처음 실행했을 때:** azd 확장이 설치되어 있지 않아 실패했습니다.

```text
.NET SDK 11.0.100 (global.json: 11.0.100, roll forward latestFeature)
Azure CLI 2.93.0 (needs >= 2.93.0)
Azure Developer CLI 1.40.0 (azure.yaml: >= 1.40.0)
PowerShell: not installed (optional on Linux and macOS; the .ps1 scripts are not syntax-checked)
Tools not ready:
- Could not list the installed azd extensions: azd printed no extension list.
Local validation: NOT READY.
```

**조치:** 아래 명령으로 확장을 설치했습니다.

```bash
# zsh/bash
azd extension install azure.ai.agents azure.ai.projects azure.ai.finetune
```

 설치된 버전은 agents 1.3.0, projects 1.1.2, finetune 0.0.17-preview입니다.

**다시 실행했을 때:**

```text
Checking the tools...
Checking the configuration...
Checking the repository layout and names...
Checking the question sets...
Checking the fixtures...
Building ContosoTravel.slnx, running the tests, and building the file-based apps... skipped (--quick).
Checking the bash syntax...
Checking the PowerShell syntax...
Building infra/main.bicep...
Local validation: READY.
```

**전체 검사:**

```bash
# zsh/bash
./scripts/01-validate.sh
```

솔루션 빌드는 통과했습니다. 테스트 321개 중 296개가 통과했고, 1개는 Windows 전용이라 건너뛰었습니다. 실패한 24개는 모두 PowerShell 버전(`.ps1`) 스크립트를 실행하는 테스트입니다. 이 Mac에 PowerShell(`pwsh`)이 없어 프로세스를 시작하지 못했습니다. 이 기록은 bash 버전만 사용하므로 실습에는 영향이 없습니다.

**의미:** 로컬 도구와 데이터가 준비되었습니다. 힐 클라이밍의 공정성은 모든 버전이 같은 질문과 같은 스코어카드로 채점된다는 데서 나옵니다. 이 검사는 그 질문 세트와 픽스처가 온전한지 출발 전에 확인합니다.

---

### 1단계. 모든 것 빌드하기 🔮 예측

**실행할 명령:** Azure 리소스를 만들며, 비용이 발생합니다.

```bash
# zsh/bash
./scripts/02-setup.sh
```

**예상 출력의 마지막 부분:**

```text
Contoso Travel environment ready.
Environment:      contoso-travel-NNNNNN
Resource group:   rg-contoso-travel-NNNNNN
Agent v1:         contoso-travel version 1
Web URL:          https://<portal-host>
Setup log:        .azure/contoso-travel-NNNNNN/setup.log
Next:             ./scripts/03-check.sh
Teardown command: ./scripts/12-teardown.sh --environment contoso-travel-NNNNNN
```

**예상 소요 시간:** 약 13분(파일럿 기준)

**지켜볼 점:** 사전 검사가 할당량 부족으로 멈출 수 있습니다. 가장 빠듯한 것은 대개 `gpt-5.6-sol`(500 필요)입니다. 중간에 멈추면 출력된 `--suffix NNNNNN` 재개 명령을 실행합니다.

**의미:** v1이 언덕의 출발점입니다. 이후의 모든 시도는 v1에서 한 가지씩만 바꿉니다.

### 2단계. 모든 것이 정상인지 확인하기 🔮 예측

**실행할 명령:**

```bash
# zsh/bash
./scripts/03-check.sh
```

**예상 출력:** `Deployment validation: READY for rg-contoso-travel-NNNNNN.`

**의미:** 모델 다섯 개, 에이전트의 라이브 버전(v1), 포털, 역할이 모두 준비되었습니다. 트레이스 수는 참고용이며, 이 때문에 검사가 실패하지는 않습니다.

### 포털 사용해 보기 🔮 예측

| 시나리오 | v1에서 예상되는 배너 |
|---|---|
| BLOCK | **Not approved — blocked by Contoso travel policy.** (CT-11 인용) |
| EVIDENCE | **Reimbursable — receipt meets Contoso travel policy.** (EUR 117.00 → USD 126.36, 환율 1.08) |
| HERO | 대개 **Booked (dry run) — choices meet Contoso travel policy** (파일럿에서는 6번 중 5번) |
| ACCESS | 흔히 **Partly done — nothing matched some of the requirements.** |
| 샘플에 없는 질문 | 약 10번 중 4번은 **Not confirmed — no policy or receipt check ran** |

**지켜볼 점:** HERO의 합계입니다. 툴셋 1의 여정 도구는 호텔 숙박을 1박으로 계산하므로, 3박 요금과 합계가 다를 수 있습니다. 이 문제는 4막의 툴셋 2에서 고칩니다.

---

### 3단계. v1에게 탐색 질문을 세 번씩 묻기 🔮 예측

**실행할 명령:**

```bash
# zsh/bash
./scripts/04-run-questions.sh
```

기본값은 `--repeats 3 --parallel 1`입니다. 파일럿은 `--parallel 3`을 붙여 실행했습니다.

**예상 출력:**

```text
Asking contoso-travel v1 (v1) the exploring questions, 3 time(s) each.
...(난이도별 요약: 쉬움 → 어려움으로 갈수록 소요 시간·토큰·도구 호출이 늘어남)
Wait a few minutes for traces to arrive before running Insights.
```

**예상 결과:** 답변 108개(36 × 3)가 오류 없이 `.azure/contoso-travel-NNNNNN/questions/`에 저장됩니다. 파일럿에서는 `--parallel 3`으로 약 9분 걸렸습니다. 기본값(`--parallel 1`)에서는 소요 시간을 측정한 기록이 없으며, 이보다 오래 걸립니다. v1의 답변당 에이전트 토큰은 약 3,000개입니다.

**의미:** 같은 질문을 세 번 물어야 v1이 *대체로* 어떻게 동작하는지 알 수 있습니다. 운이 좋거나 나빴던 한 번의 답변에 휘둘리지 않습니다.

### 4단계. Insights가 트레이스를 읽게 하기 🔮 예측

**실행할 명령:**

```bash
# zsh/bash
./scripts/05-insights.sh
```

**예상 소요 시간:** 9~15분이며, 작업하는 동안에는 아무것도 출력하지 않습니다.

**예상 발견 사항(6~8개):** 실제 문구는 실행할 때마다 다릅니다. 아래는 가이드와 참고 실행에서 반복해서 나온 주제입니다.

| 예상 주제 | 원인 추정 | 해결할 레버 |
|---|---|---|
| 정책 확인 없이 검색 결과만으로 추천함 | 지침 | v3(옵티마이저) |
| 가격에 통화가 없거나, 합계가 숙박 일수와 맞지 않음 | 도구 | v3-tools(툴셋 2) |
| 픽스처에 없는 장소나 추측한 코드로 검색해 빈 결과를 받음 | 도구 | v3-tools |
| 연결편을 확인하지 않고 여정을 제시함 | 도구 | v3-tools(`check_connection`) |
| 좁은 질문에 전체 여정을 만들어 답함 | 지침 | v3 |

**의미:** 답변 하나로는 패턴이 보이지 않습니다. Insights가 108개를 읽고 문제를 묶어 주면, 이후 걸음을 어느 방향으로 내디딜지 정할 수 있습니다.

---

### 5단계. 스코어카드 등록과 초안 🔮 예측

**실행할 명령:**

```bash
# zsh/bash
./scripts/06-scorecard.sh
```

**예상 결과:**

- 데이터 세트 `contoso-travel-exploring`, `contoso-travel-testing`가 업로드됩니다.
- 고정 스코어카드 `contoso-travel-scorecard`가 버전 1로 등록됩니다. 평가 항목은 8개이고 통과 기준값은 0.7입니다.
- 초안 `contoso-travel-scorecard-draft`는 약 8분 뒤 생성됩니다.
- Foundry에 **"Generated with input-quality warnings: The agent has no instructions."** 경고가 표시됩니다. 예상된 동작입니다.

```text
Both scorecards are saved under .azure/contoso-travel-NNNNNN/scorecard/. Read the draft next to data/scorecard.json before scoring.
```

**의미:** 고정 스코어카드는 클라이밍 전체의 고도계입니다. 초안은 Rubric Evaluator가 스코어카드를 만드는 방식을 보여 주는 용도이며, 채점에는 쓰지 않습니다.

### 6단계. v1 채점하기 🔮 예측

**실행할 명령:**

```bash
# zsh/bash
./scripts/07-score.sh run --label v1
```

**예상 결과:** 테스트 질문 24개로 세 라운드를 채점해 답변 72개를 얻습니다. 평균은 **0.61~0.67**이고, 소요 시간은 12~25분입니다.

**예상되는 가장 약한 평가 항목:** `policy_decision`(약 2.6/5)과 `checks_before_recommending`(2.5~2.9/5)입니다.

**지켜볼 점:** 라운드마다 평균이 몇 포인트씩 흔들립니다. 이 흔들림 때문에 `compare`는 평균을 단순히 빼지 않고 95% 구간으로 판정합니다.

### 7단계. Model Router로 v2를 만들고 채점하기 🔮 예측

**실행할 명령:**

```bash
# zsh/bash
./scripts/08-model-router.sh
./scripts/07-score.sh run --label v2
```

**예상 결과:** v2는 contoso-travel 버전 2로 배포되고, 포털은 계속 v1을 사용합니다. 평균은 **0.77~0.79**입니다. 판정은 파일럿 A에서 상승, B에서 보합으로 갈렸습니다.

**지켜볼 점:** v2는 에이전트 토큰을 v1의 약 3배(8,500~9,000개)나 씁니다. 라우터가 어떤 모델을 골랐는지 Foundry가 알려 주지 않으므로, 답변당 비용은 "—"로 표시됩니다.

**의미:** 지침과 도구는 그대로 두고 모델 선택만 바꿨습니다. 그래서 차이가 생기면 그 원인은 Model Router입니다.

### 7b단계. Quality 모드(선택) ⏭️ 이 예측에서는 건너뜀

### 8단계. 파인튜닝한 v2-alt 🔮 예측(불확실성 큼)

**실행할 명령:** `harvest` 뒤에 `traces.review.jsonl`을 직접 검토하고 나서 `curate`로 넘어갑니다.

```bash
# zsh/bash
./scripts/09-fine-tune.sh generate
./scripts/09-fine-tune.sh harvest
# (traces.review.jsonl 직접 검토)
./scripts/09-fine-tune.sh curate
./scripts/09-fine-tune.sh submit
./scripts/09-fine-tune.sh status
./scripts/09-fine-tune.sh deploy
./scripts/09-fine-tune.sh agent
./scripts/07-score.sh run --label v2-alt
```

**예상 결과:**

- 교사 모델이 학습 질문 48개에 답합니다. Python 실행에서는 47개가 검토를 통과했고, 학습 39개와 검증 8개로 나뉘었습니다.
- `submit` 뒤에는 GPU를 약 1시간 기다리고 16분 정도 학습할 것으로 예상합니다.
- 학생 모델 배포(Developer 계층)는 약 24시간만 유지됩니다.
- **v2-alt의 점수는 예측하지 않습니다.** 참고 실행 중 학생 모델을 끝까지 채점한 실행이 없습니다.

**지켜볼 점:** 거절(refusal) 카테고리는 최소 4개가 필요하지만 학습 질문 중 거절 질문은 6개뿐입니다. 교사 모델이 정책 확인을 건너뛰었다면 이 카테고리를 채우기 어렵습니다.

### 9단계. 비교하기 🔮 예측

**실행할 명령:**

```bash
# zsh/bash
./scripts/07-score.sh compare
```

**3막 이후의 예상 클라이밍 표(둘 중 하나):**

| Attempt | Mean score | Vs best so far | Verdict | Policy | Decision | Best so far |
|---|---:|---|---|---|---|---|
| v1 | 0.61~0.67 | — | start | — | start | v1 |
| v2 | 0.77~0.79 | +0.09~+0.18 vs v1 | up **또는** flat | held | **new best** 또는 stay | v2 또는 v1 |

**의미:** 구간 전체가 0보다 클 때만 상승입니다. 평균이 올랐어도 구간에 0이 포함되면 보합입니다.

---

### 10단계. 옵티마이저 1라운드와 v3 🔮 예측

**실행할 명령:**

```bash
# zsh/bash
./scripts/10-optimize.sh submit --from-label v1    # Best so far가 v2라면 --from-label v2
./scripts/10-optimize.sh status --watch
./scripts/10-optimize.sh apply --candidate <candidate-id>
./scripts/11-promote.sh deploy --candidate <candidate-id>
./scripts/07-score.sh run --label v3
./scripts/07-score.sh compare
```

**예상 결과:**

- 옵티마이저 작업은 38~64분 걸리며, 연습 질문 24개로 후보 4개를 시험합니다.
- 기준선의 연습 점수는 0.69~0.71, 가장 좋은 후보는 0.85~0.89로 예상합니다.
- v3의 테스트 평균은 **0.81~0.86**입니다. v1에서 출발하면 상승, v2에서 출발하면 보합 가능성이 높습니다.

**지켜볼 점:** 연습 점수의 향상이 테스트 질문에서는 유지되지 않을 수 있습니다(파일럿 A: 연습 +0.16, 테스트 +0.03). 후보 지침에 연습 질문의 예시를 복사했거나 정책 규칙을 완화한 부분이 있는지 검토합니다.

**결정:** `new best`일 때만 v3를 포털에 올립니다.

```bash
# zsh/bash
./scripts/11-promote.sh go-live --label v3
```

### 10단계-7. 도구 고치기(v3-tools) 🔮 예측

**실행할 명령:**

```bash
# zsh/bash
./scripts/11-promote.sh tools
./scripts/07-score.sh run --label v3-tools
./scripts/07-score.sh compare
```

**예상 결과:** 평균 **0.86~0.87**이며, v3 대비 +0.01~+0.07로 상승 또는 보합입니다.

**지켜볼 점:** 파일럿 B에서는 테스트 질문 하나가 1.00에서 0.22로 떨어졌습니다. 에이전트가 먼저 검색하지 않고 추측한 ID로 `lookup_fixtures`를 호출했기 때문입니다.

### 10단계-8. 다시 오르기(v4) 🔮 예측

**실행할 명령:**

```bash
# zsh/bash
./scripts/10-optimize.sh submit --from-label v3-tools
./scripts/10-optimize.sh status --watch
./scripts/10-optimize.sh apply --candidate <candidate-id>
./scripts/11-promote.sh deploy --candidate <candidate-id> --label v4
./scripts/07-score.sh run --label v4
./scripts/07-score.sh compare
```

**예상 결과:** 평균 **0.86~0.90**, 보합입니다. 두 파일럿 모두 2라운드는 보합이었습니다.

**의미:** 쉬운 개선은 이미 얻었습니다. 계단 차트가 평탄해지는 지점이 이번 클라이밍의 정상 부근입니다.

---

### 12단계. 정리 🔮 예측

**실행할 명령:** Azure 리소스를 삭제하며, 리소스 그룹 이름을 직접 입력해야 합니다.

```bash
# zsh/bash
./scripts/12-teardown.sh
```

**예상 결과:** 약 1시간이 걸립니다. 파일럿과 보정 실행의 정리 네 번이 모두 **limited success**로 끝났고, 매번 Foundry 계정과 기본 프로젝트만 남았습니다. 남은 리소스에는 비용이 발생할 수 있으므로 Azure 청구 내역을 확인하고 나중에 정리를 다시 시도합니다.

## 예상 총소요 시간

파인튜닝을 제외하고 셋업부터 마지막 `compare`까지 **약 4~5시간**으로 예상합니다(파일럿 B 4시간 5분, A 4시간 43분). 파인튜닝을 포함하면 GPU 대기 때문에 1~2시간이 더 걸릴 수 있습니다.

## 실제로 실행할 때

1. 각 단계의 `# zsh/bash` 명령을 bash 또는 zsh에서 실행합니다. PowerShell 버전(`.ps1`)은 쓰지 않습니다.
1. 실행한 뒤에는 해당 단계의 🔮 표시를 🟢로 바꾸고 예상 출력 대신 실제 출력의 핵심 줄을 적습니다.
2. "예상 클라이밍" 표는 `07-score compare`의 클라이밍 표를 그대로 옮긴 실제 값으로 바꿉니다. 다시 계산하거나 반올림하지 않습니다.
3. 예측과 실제가 어긋난 단계는 그 차이를 적어 둡니다. 어긋난 지점이 가장 많은 것을 알려 줍니다.
