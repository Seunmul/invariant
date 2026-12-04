# Invariant

[English](README.md) | [한국어](README.ko.md)

**AI가 코드를 작성하더라도, 시스템을 이해하는 사람은 개발자여야 합니다.**

Invariant는 인공지능(AI) 코딩 도구인 Codex와 Claude Code를 위한 엔지니어링 하네스(규약·절차·검사 도구)입니다.
시스템 및 임베디드 소프트웨어(SW)의 아키텍처, 코드, 명칭, 문서와 검증 증적의 정합성 유지를 지원합니다.

Invariant에는 이 프로젝트를 만든 개발자의 시스템 SW 검토 방식이 담겨 있습니다.
예를 들어 두 코어가 같은 스핀락을 획득했다는 로그를 보면, “임계영역에 동시에 들어가지 않았다는 것도
이 로그로 알 수 있는가?”라고 묻습니다. 요구사항에서 테스트까지 내려가고, 관측 결과에서 출발해
어디까지 입증했는지 다시 확인합니다. 이 방식 중 무엇을 채택할지는 각 프로젝트에서 합의합니다.
작은 변경은 해당 동작을 확인하고 답변에 결과를 남기는 것만으로 마칠 수 있습니다.

## 왜 Invariant인가?

| 기능 | 기대 효과 |
| --- | --- |
| 공통 엔지니어링 표준 | 예측 가능한 아키텍처, 명칭 및 문서 |
| Agent Skill | 재귀적 질문, 설계, 구현, 검토 및 검증 |
| Lint(코드·문서 자동 검사) 및 포맷 설정 | Markdown, Python, C/C++ 규약의 일관성 |
| 로컬 정책 검사 | 호스팅 지속적 통합(Continuous Integration, CI) 없이 구조적 불일치 검출 |

빌드 성공은 설계 정합성을 보장하지 않습니다. 모든 산출물에는 MECE
(Mutually Exclusive, Collectively Exhaustive: 상호 배타적이며 전체를 포괄하는) 계층 구조와
목적부터 결과까지 논리적으로 이어지는 스토리라인이 필요합니다.

## 엔지니어링 표준 및 관계

![문서 의존 관계 그래프](assets/document-graph.png)

화살표는 선행 문서에서 의존 문서로 향하며 계층을 뜻하지 않습니다.
Front matter(문서 메타데이터)의 `depends_on`에 선행 문서 식별자(ID)를 선언하면
[인덱스](.index.json)와 [그래프](assets/document-graph.dot)가 생성됩니다.

1. [엔지니어링 원칙](standards/01-principles.md)
2. [아키텍처 및 레포지토리 구조](standards/02-architecture.md)
3. [네이밍 및 코딩 규약](standards/03-coding.md)
4. [문서 규약](standards/04-documentation.md)
5. [산출물 및 변경 관리](standards/05-artifacts-and-change-control.md)
6. [품질 게이트](standards/06-quality-gates.md)
7. [Agent 협업](standards/07-agent-collaboration.md)

## 엔지니어링 워크플로

인수 기준(Acceptance criteria)은 변경을 승인하기 위해 충족해야 하는 검증 가능한 조건입니다.

![Invariant 엔지니어링 워크플로](assets/engineering-workflow-ko.png)

[편집 가능한 원본](assets/engineering-workflow-ko.svg)

합의된 단계를 순서대로 수행하고, 미충족 시 해당 단계부터 재수행합니다.
검증 완료는 릴리즈 승인이 아닙니다.

`recursive-why`는 전 단계의 판단을 질문합니다. 질문·답변·평가 5회 완료 시 또는
추론 정체 시 `escape-deadlock`을 자동 호출해 관점을 전환합니다.
Agent가 횟수를 관리하며 별도 런타임 스케줄러는 없습니다.

| 스킬 | 산출물 |
| --- | --- |
| [`recursive-why`](skills/recursive-why/SKILL.md) | 확정된 판단, 근거 및 미해결 사항 (전 단계) |
| [`escape-deadlock`](skills/escape-deadlock/SKILL.md) | 대안 관점, 반례 및 재검토 판단 |
| `design-system` | 요구사항, 컴포넌트 계약 및 인수 기준 |
| `implement-change` | 변경 범위 내 코드 및 테스트 |
| `maintain-docs` | 정합성이 유지된 문서, 그림 및 인덱스 |
| `verify-change` | 재현 가능한 검증 증적 |
| `audit-quality` | 하향식·상향식 검토 결과 |

## 활용 사례

| 상황 | Invariant 활용 방법 |
| --- | --- |
| 신규 프로젝트 개발 | 구현 전에 컴포넌트 경계, 진입점, 네이밍 규약을 정의합니다. |
| 기존 SW 리팩토링 | 변경 범위를 제한하고 기존 동작을 보존하며 인터페이스, 테스트, 문서를 맞춥니다. |
| 임베디드 SW 개발 | 자원 소유권, 동시성, 타이밍 가정 및 실패 경로를 검토합니다. |
| AI가 생성한 변경 검토 | 요구사항에서 코드와 테스트로 추적하고 코드에서 실제 동작을 역추적합니다. |
| 엔지니어링 문서 관리 | 안정적인 식별자, 구조화된 본문 및 일관된 아키텍처 그림을 적용합니다. |

예: `timeout`을 `timeout_ms`로 변경하기 전 단위가 밀리초인지 확인하고,
호출부와 문서를 수정한 뒤 기존 동작을 검증합니다.

Agent 요청 예시:

> recursive-why와 audit-quality 스킬로 아키텍처, 코드, 테스트의 정합성을 검토해 주세요.
> 증적과 미해결 항목을 보고하고, 관련 없는 파일은 변경하지 마세요.

## 프로젝트 적용 합의

설치·적용 전에 [적용 계획](templates/adoption.md)으로 표준·스킬·프로파일·진입점별
채택·조정·미적용을 사용자와 합의합니다. 설치는 동의가 아니며 어느 규약도 자동으로 우선하지 않습니다.

## 빠른 시작

사전 조건: Git, Python 3.10 이상, 대상 디렉토리. 빈 프로젝트에서 시험합니다.

```sh
git clone https://github.com/Seunmul/invariant.git
cd invariant
project_dir="$(mktemp -d)"
python3 scripts/install.py "$project_dir" --profile python --profile c-cpp --dry-run
python3 scripts/install.py "$project_dir" --profile python --profile c-cpp
cd "$project_dir"
python3 .invariant/check.py
```

기대 결과: `PASS: repository policy checks`. 실제 프로젝트는
`project_dir`에 기존 경로를 지정하고 합의된 프로파일(공통 기본 포함)을 선택합니다.
리비전과 모의 설치를 검토합니다. 기존 파일은 덮어쓰지 않습니다.

레포지토리 루트에서 사용자와 합의한 기존 설정은 설치 대상에서 제외합니다.

```sh
python3 scripts/install.py "$project_dir" --profile python --omit AGENTS.md --omit ruff.toml --dry-run
```

검토 후 `--dry-run`을 제거합니다. 합의된 지침은 `.invariant/agent-instructions.md`에서
연계하고 제외 설정은 별도 검토합니다. 충돌·버전 갱신은 수동 검토하며 체크섬을 임의로 변경하지 않습니다.
대상 프로젝트에서 Codex 또는 Claude Code 세션을 시작합니다. 외부 Lint는 별도 설치·실행합니다.

기존 프로젝트에서는 대상 루트에서 설치된 파일부터 확인할 수 있습니다.

```sh
python3 .invariant/check.py --snapshot-only
```

기대 결과는 `PASS: installation snapshot`입니다. 프로젝트 규약 검사까지 합의했다면 옵션 없이 실행합니다.
실제 세션에서 에이전트의 판단을 평가할 때는 [행동 시나리오](tests/agent_behavior.md)를 사용합니다.
공개 스킬과의 판정 정확도·토큰 사용량은 [비교 벤치마크](tests/agent_behavior.md#compare-individual-skills)에서 확인할 수 있습니다.

## 구성

| 경로 | 역할 |
| --- | --- |
| `assets/` | 워크플로·문서 관계 그래프 원본 및 렌더링 이미지 |
| `standards/` | 엔지니어링 규칙 및 규약 |
| `skills/` | 범용 Agent 스킬 7종 (단계별 5종, 공통 2종) |
| `profiles/` | Markdown, Python, C/C++ Lint 설정 |
| `adapters/` | Codex 및 Claude Code 진입점 |
| `templates/` | 적용 계획, 아키텍처, 검토 기록 및 Pull Request 템플릿 |
| `scripts/` | 설치기, 정책 검사기 및 문서 인덱스 생성기 |
| `tests/` | 회귀 및 의도적 오류 검출 테스트 |

설치 정책: `.invariant/`; 스킬: `.agents/skills/`, `.claude/skills/`.
명칭: **Invariant**(제품), `invariant`(레포지토리), `INV-STD-NNN`(표준 ID).

## Invariant 자체 검증

| 범위 | 명령어 |
| --- | --- |
| 레포지토리 | `python3 scripts/check.py` |
| 회귀 테스트 | `python3 -m unittest discover -s tests -v` |
| 문서 인덱스 및 그래프 | `python3 scripts/generate_document_index.py --check --render` |
| 설치된 프로젝트 | `python3 .invariant/check.py` |

Ruff, markdownlint-cli2, Graphviz 설치 후 레포지토리 루트에서 실행합니다.

```sh
ruff check --config profiles/python/ruff.toml scripts tests
ruff format --check --config profiles/python/ruff.toml scripts tests
markdownlint-cli2 --config profiles/common/.markdownlint-cli2.yaml "**/*.md" "#.git" "#.venv" "#build"
```

기대 결과: 종료 코드 0. [품질 게이트](standards/06-quality-gates.md)에 검사 범위와 한계가 있습니다.
메타데이터 변경 시 [이미지 생성 가이드](assets/README.md)에 따라 그림을 재생성·커밋합니다.
GitHub에서 실시간 렌더링하지 않습니다. `--render` 생략 시 JSON(JavaScript Object Notation) 인덱스와
DOT(Graphviz 원본)만 처리합니다. 설치 프로젝트는 `python3 .invariant/generate_document_index.py`를 사용합니다.
호스팅 CI 워크플로는 제공하지 않습니다.

## 호환성 참고 자료

- [Codex AGENTS.md](https://developers.openai.com/codex/guides/agents-md)
- [Codex skills](https://developers.openai.com/codex/skills)
- [Claude Code memory](https://code.claude.com/docs/en/memory)
- [Claude Code skills](https://code.claude.com/docs/en/skills)
- [Agent Skills specification](https://agentskills.io/specification)

독립적인 엔지니어링 기준이며 인증 체계가 아닙니다. 비공개 프로젝트 데이터,
인증 정보 또는 특정 조직의 사양을 포함하지 않습니다.
