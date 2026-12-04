# Invariant

[English](README.md) | [한국어](README.ko.md)

**AI가 코드를 작성하더라도, 시스템을 이해하는 사람은 개발자여야 합니다.**

Invariant는 인공지능(AI) 코딩 보조 도구인 Codex와 Claude Code를 위한
엔지니어링 하네스(규약, 워크플로 및 검사 도구의 집합)입니다.
시스템 및 임베디드 소프트웨어(SW) 개발에 중점을 두고, 변경 과정에서 아키텍처, 소스 코드,
명칭, 문서와 검증 증적의 정합성을 유지하도록 지원합니다.

## 왜 Invariant인가?

빌드가 성공했다고 해서 이해하기 쉬운 소프트웨어이거나 설계 문서가 정확하다는
보장은 없습니다. Invariant는 AI Agent와 개발자가 동일한 엔지니어링 규율을
따를 수 있도록 지원합니다.

| 기능 | 기대 효과 |
| --- | --- |
| 공통 엔지니어링 표준 | 예측 가능한 아키텍처, 명칭 및 문서 |
| Agent Skill | 재귀적 질문, 설계, 구현, 검토 및 검증 |
| Lint(코드·문서 자동 검사) 및 포맷 설정 | Markdown, Python, C/C++ 규약의 일관성 |
| 로컬 정책 검사 | 호스팅 지속적 통합(Continuous Integration, CI) 없이 구조적 불일치 검출 |

Invariant는 모든 엔지니어링 산출물에 명확한 계층 구조와
MECE(Mutually Exclusive, Collectively Exhaustive: 상호 배타적이고 전체를 포괄하는 분류)를
요구합니다. 선언한 범위를 중복 없이 분해하고 공통 관심사는 참조로 연결합니다.
모든 산출물에는 목적과 전제에서 논리 또는 실행 과정을 거쳐 결과로
이어지는 명확하고 적확한 엔지니어링 스토리라인이 있어야 합니다.

## 엔지니어링 표준 및 관계

![문서 의존 관계 그래프](assets/document-graph.png)

화살표는 선행 문서에서 이를 참조하는 문서로 향하며, 상위·하위 계층 관계를 의미하지 않습니다.
Front matter(문서 상단의 메타데이터) 내 `depends_on`에 선행 문서의
ID를 선언하면 [문서 인덱스](.index.json)와
[그래프 원본](assets/document-graph.dot)이 생성됩니다.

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

필요한 단계를 순서대로 수행합니다. 검사 또는 검토에서 미충족 사항이 발견되면
해당 단계부터 재수행합니다. 검증 완료는 릴리즈 승인을 의미하지 않습니다.

`recursive-why`는 모든 단계에 적용합니다. 증적을 확인하고 중요한 가정을
재귀적으로 질문하며 판단을 기록합니다. 전제가 바뀐 질문만 다시 검토합니다.
질문 사이클 5회마다 또는 추론이 정체될 때 `escape-deadlock`을 자동 호출하여
다른 관점에서 판단을 재검토합니다. 횟수는 Agent가 관리하며
별도 런타임 스케줄러는 제공하지 않습니다.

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

예를 들어 `timeout` 매개변수를 `timeout_ms`(밀리초)로 변경한다면 실제 단위를 확인하고,
영향받는 호출부와 문서를 수정하며 기존 동작이 유지되는지 검증해야 합니다.
의미 있는 네이밍 변경은 단순한 서식 수정이 아닌 엔지니어링 변경입니다.

Agent 요청 예시:

> recursive-why와 audit-quality 스킬로 아키텍처, 코드, 테스트의 정합성을 검토해 주세요.
> 증적과 미해결 항목을 보고하고, 관련 없는 파일은 변경하지 마세요.

## 프로젝트 적용 합의

설치 또는 규약 적용 전에 각 표준, 스킬, 검사 프로파일 및 Agent 진입점의
적용 방식을 사용자와 합의합니다. [적용 계획](templates/adoption.md)에
요소별 채택·조정·미적용을 기록합니다. 설치가 동의를 의미하지 않으며,
어느 규약도 일방적으로 우선하지 않습니다.

## 빠른 시작

사전 조건: Git, Python 3.10 이상, 기존 대상 프로젝트 디렉토리.
다음 예제는 빈 임시 프로젝트에서 설치와 검사를 수행합니다.

```sh
git clone https://github.com/Seunmul/invariant.git
cd invariant
project_dir="$(mktemp -d)"
python3 scripts/install.py "$project_dir" --profile python --profile c-cpp --dry-run
python3 scripts/install.py "$project_dir" --profile python --profile c-cpp
cd "$project_dir"
python3 .invariant/check.py
```

기대 결과: `PASS: repository policy checks`. 실제 프로젝트에 적용하려면
`project_dir`에 기존 프로젝트 경로를 지정합니다.

필요한 언어 프로파일만 선택합니다. 공통 프로파일은 기본 포함됩니다.
소스 리비전과 dry run을 검토하세요. 설치기는 기존 파일을 덮어쓰지 않습니다.
충돌이나 이전 버전의 마이그레이션은 수동으로 처리합니다.

Invariant 레포지토리 루트에서, 기존 진입점이나 프로파일을 유지하기로 합의했다면 해당 루트
파일을 명시적으로 제외합니다. 예:

```sh
python3 scripts/install.py "$project_dir" --profile python --omit AGENTS.md --omit ruff.toml --dry-run
```

계획을 검토한 뒤 `--dry-run`을 제거하여 설치합니다. 합의된 경우 기존
진입점에 `.invariant/agent-instructions.md`의 지침을 연계합니다.
제외된 설정은 별도로 검토합니다. 설치 명세는 설치 시점 파일과의 불일치를
검출하며, 의도적인 변경은 명시적으로 검토한 마이그레이션으로 처리합니다.

대상 프로젝트에서 Codex 또는 Claude Code 세션을 새로 시작하세요.
설치된 지침과 스킬이 공통 규칙을 제공하며, 외부 Lint 도구는 별도로 설치하고 실행합니다.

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

설치된 정책은 `.invariant/`에 위치하며 스킬은 `.agents/skills/`와
`.claude/skills/`로 복사됩니다. 공식 명칭은 **Invariant**(제품),
`invariant`(레포지토리), `INV-STD-NNN`(표준 식별자, ID)입니다.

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

모든 명령의 종료 코드는 0이어야 합니다. 그림 재현 방법은
[이미지 생성 가이드](assets/README.md)를 참조하세요.
검사 범위와 한계는 [품질 게이트](standards/06-quality-gates.md)를 참조하세요.
검사는 로컬에서 수행하며 호스팅 CI 워크플로를 제공하지 않습니다.

문서 메타데이터를 수정한 후 로컬에서 재생성하고 검증합니다.

```sh
python3 scripts/generate_document_index.py --render
python3 scripts/generate_document_index.py --check --render
```

변경 후 생성물을 커밋하며 GitHub에서 실시간 렌더링하지 않습니다.
Graphviz로 이미지를 생성합니다. `--render`를 생략하면
JSON(JavaScript Object Notation) 인덱스와 DOT(Graphviz 그래프 원본)만
처리합니다. 설치된 프로젝트에서는
`python3 .invariant/generate_document_index.py`를 사용합니다.

## 호환성 참고 자료

- [Codex AGENTS.md](https://developers.openai.com/codex/guides/agents-md)
- [Codex skills](https://developers.openai.com/codex/skills)
- [Claude Code memory](https://code.claude.com/docs/en/memory)
- [Claude Code skills](https://code.claude.com/docs/en/skills)
- [Agent Skills specification](https://agentskills.io/specification)

독립적인 엔지니어링 기준이며 인증 체계가 아닙니다. 비공개 프로젝트 데이터,
인증 정보 또는 특정 조직의 사양을 포함하지 않습니다.
