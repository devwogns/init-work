# init-work 스킬

작업 공간과 초기 문서를 생성하고, 계획·진행·결정 기록의 기본 구조를 설정하는 스킬이다. 생성 위치는 생성기가 제안하고 사용자가 그대로 승인하거나 다른 경로를 입력해 정하며, 위치에 따라 프로젝트 공식 지침(전역용) 또는 로컬 작업 문서(서브용)로 한국어 문서 7개를 생성한다. 날짜·시각은 KST를 사용한다. [skills.sh의 CLI](https://skills.sh/docs/cli)로 다른 프로젝트나 사용자 전역 위치에 설치할 수 있다. 일반 사용자는 생성 스크립트보다 `$init-work`를 호출하는 방식을 사용한다.

## 설치

설치에는 Node.js와 npm(`npx`), Git이 필요하다. 작업 생성에는 [uv](https://docs.astral.sh/uv/getting-started/installation/)가 필요하며, Python 3.11+와 스크립트 의존성은 `uv`가 준비한다.

설치 원본은 GitHub 저장소 <https://github.com/devwogns/init-work>다.

### 다른 프로젝트에 설치

**설치할 대상 프로젝트 루트에서** 실행한다. 아래 명령은 Codex와 Claude Code에 `init-work` 하나만 설치한다. 한 에이전트만 사용한다면 `--agent codex` 또는 `--agent claude-code`로 바꾼다.

```text
npx skills add https://github.com/devwogns/init-work --skill init-work --agent codex claude-code --yes
```

여러 프로젝트에서 공통으로 사용하려면 같은 명령에 `--global`을 추가한다.

```text
npx skills add https://github.com/devwogns/init-work --skill init-work --agent codex claude-code --global --yes
```

저장소가 비공개인 동안에는 설치하는 계정에 이 저장소의 읽기 권한이 있어야 하며, clone할 수 있도록 Git 인증을 먼저 설정한다. 원격 명령은 GitHub의 main에 반영된 최신 내용을 설치한다. 아직 반영하지 않은 변경은 아래 로컬 설치로 확인한다.

### 특정 버전 설치

배포한 버전은 `vX.Y.Z` 태그로 남는다(변경 내용은 `CHANGELOG.md`). 저장소 주소 대신 태그를 가리키는 주소를 넘기면 그 버전을 설치한다. `--global` 등 나머지 옵션은 위와 같다.

```text
npx skills add https://github.com/devwogns/init-work/tree/v0.1.2 --skill init-work --agent codex claude-code --yes
```

`v0.1.0`은 저장소 루트를 스킬 폴더로 쓰던 구조라 관리 저장소의 `AGENTS.md`·`CLAUDE.md`·테스트까지 함께 설치된다. `v0.1.1`부터는 `skills/init-work/`만 설치된다.

### 로컬 원본에서 설치

대상 프로젝트 루트에서 실행한다. `<skill-source>`를 `SKILL.md`, `agents/`, `scripts/`, `assets/` 등 배포 파일만 들어 있는 폴더의 절대 경로로 바꾼다. 로컬 작업 기록이나 캐시가 있는 관리 저장소에서는 먼저 아래 [로컬 설치용 원본 준비](#로컬-설치용-원본-준비)를 따른다.

```text
npx skills add "<skill-source>" --skill init-work --agent codex claude-code --yes
```

원본과 설치 대상은 별도 폴더를 사용한다. 이미 스킬 원본을 포함한 프로젝트에서는 재설치 없이 사용한다. 로컬 설치는 복사한 시점의 내용이며, 원본 변경 후에는 설치 명령을 다시 실행한다.

### 설치 확인과 구조

```text
npx skills list
```

전역 설치는 `npx skills list --global`로 확인한다. 실행 중인 에이전트에서 보이지 않으면 새 세션에서 스킬을 호출한다. Windows 등에서 심볼릭 링크를 사용할 수 없으면 설치 명령에 `--copy`를 추가한다.

CLI는 대상 에이전트에 맞는 설치 위치와 연결을 관리한다. 별도 npm 패키지나 설치 스크립트는 필요하지 않다. 다른 파일을 참조하는 진입점만 복사하지 말고, 아래의 완전한 스킬 폴더(`skills/init-work/`)를 설치 원본으로 사용한다.

명령 옵션과 설치 범위는 [공식 CLI 문서](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-add)를 따른다.

## 독립 GitHub 저장소 구성

이 폴더를 `init-work` 스킬의 관리 저장소([`devwogns/init-work`](https://github.com/devwogns/init-work))로 사용한다. 원래 프로젝트의 문서·작업 기록·Git 이력·에이전트 설정은 포함하지 않는다.

```text
<repository>/
├── AGENTS.md             관리 저장소 기여 지침(설치되지 않음)
├── CLAUDE.md
├── README.md
├── CHANGELOG.md
├── .gitignore
├── skills/init-work/     배포되는 스킬 폴더
│   ├── SKILL.md
│   ├── agents/openai.yaml
│   ├── scripts/create_task.py
│   └── assets/task-template/
└── tests/
```

설치 CLI는 `SKILL.md`가 들어 있는 폴더를 통째로 설치한다. 그래서 배포 파일은 `skills/init-work/`에만 두고, 저장소 루트의 지침·README·CHANGELOG·테스트는 설치되지 않는 관리용 파일로 둔다. 스킬 폴더에는 `AGENTS.md`·`CLAUDE.md`를 두지 않으며, `tests/test_distribution.py`가 이를 검사한다.

`skills/init-work/assets/task-template/` 아래의 `CLAUDE.md`와 `variants/global/AGENTS.md`·`variants/sub/AGENTS.md`는 배포에 필요한 범용 템플릿이다. 서브용 작업 생성 뒤 대상 저장소에서 로컬 지침으로 제외되는 파일과 구분한다. 관리 저장소의 `.gitignore`는 `.remember/`, `tasks/`, Python 캐시·가상환경, `node_modules/`를 Git 추적 대상에서 제외한다. 이 파일들은 배포 원본에도 포함하지 않는다. 대상 프로젝트에 서브용 작업을 생성할 때는 `.gitignore`를 변경하지 않고 Git의 `info/exclude`에 로컬 지침 경로만 추가한다.

저장소는 비공개로 운영하며 공개 여부는 별도로 결정한다. 공개 전에는 배포할 파일과 라이선스를 확인한다. 이 스킬의 작업 생성 절차는 저장소 생성·커밋·푸시·공개 전환을 수행하지 않는다.

### 로컬 설치용 원본 준비

`skills` 1.7.4에서 로컬 설치가 `.gitignore`에 등록된 파일도 복사하는 것을 확인했다. 테스트를 실행하면 `skills/init-work/scripts/`에 Python 캐시(`__pycache__/`)가 생길 수 있으므로, 관리 저장소에서 설치할 때는 아래처럼 배포 파일만 별도 임시 폴더로 복사한다. 파일 목록은 스킬 폴더에 파일을 추가할 때 함께 갱신한다.

관리 저장소 루트에서 실행하는 PowerShell 예시다. 원본을 수정하거나 Git에 파일을 추가하지 않는다.

```powershell
$skillSource = Join-Path (Get-Location).Path 'skills/init-work'
$skillExport = Join-Path ([System.IO.Path]::GetTempPath()) ('init-work-export-' + [guid]::NewGuid().ToString('N'))
$skillFiles = @(
    'SKILL.md', 'agents/openai.yaml',
    'scripts/create_task.py',
    'assets/task-template/CLAUDE.md', 'assets/task-template/README.md',
    'assets/task-template/ROADMAP.md', 'assets/task-template/PROGRESS.md',
    'assets/task-template/decisions.md', 'assets/task-template/evidence/README.md',
    'assets/task-template/variants/global/AGENTS.md',
    'assets/task-template/variants/sub/AGENTS.md'
)
foreach ($skillFile in $skillFiles) {
    $skillDestination = Join-Path $skillExport $skillFile
    New-Item -ItemType Directory -Force -Path (Split-Path -Parent $skillDestination) -ErrorAction Stop | Out-Null
    Copy-Item -LiteralPath (Join-Path $skillSource $skillFile) -Destination $skillDestination -ErrorAction Stop
}
$skillExport
```

출력된 경로를 로컬 설치 명령의 `<skill-source>`로 사용한다. 다른 셸에서도 같은 파일 목록을 빈 폴더에 복사한다. 저장소 전체를 재귀 복사하거나 설치 대상 프로젝트 안에 원본 폴더를 두지 않는다.

## 버전 관리

스킬 버전은 `skills/init-work/SKILL.md` frontmatter의 `metadata.version` 값 하나를 기준으로 하며, 설치된 스킬에서도 같은 값을 확인할 수 있다. 버전은 [유의적 버전](https://semver.org/lang/ko/)(`MAJOR.MINOR.PATCH`)을 따르고 변경 내용은 `CHANGELOG.md`에 기록한다. main의 각 배포 커밋에는 같은 번호의 주석 태그 `vX.Y.Z`를 붙인다.

| 올릴 자리 | 기준 |
|---|---|
| MAJOR | 호출하는 쪽이 바뀌어야 하는 변경 — 질문 순서·필수 입력, 생성 문서의 구성·이름, 템플릿 토큰, 생성기 CLI 옵션을 제거하거나 호환되지 않게 바꿈 |
| MINOR | 기존 사용법을 유지한 기능 추가 |
| PATCH | 버그 수정, 문구 정리, 동작이 같은 내부 변경 |

1.0.0 전에는 호환을 깨는 변경도 MINOR로 올릴 수 있으며, 이 경우 `CHANGELOG.md`에 `변경` 항목으로 밝힌다. `skills/init-work/` 밖만 바뀌는 변경(관리 저장소의 `AGENTS.md`·`CLAUDE.md`, `README.md`·`CHANGELOG.md` 설명, 테스트, `.remember/` 등)은 버전을 올리지 않는다. 설명 변경은 `[Unreleased]`에 적어 두고 다음 배포 버전에 포함한다.

배포 절차는 다음과 같다.

1. 작업 브랜치에서 변경할 때마다 `CHANGELOG.md`의 `[Unreleased]` 아래에 `추가`·`변경`·`수정`·`제거` 항목으로 적는다.
2. main에 반영하기 전에 작업 브랜치에서 `metadata.version`을 올리고, `[Unreleased]` 항목을 `## [X.Y.Z] - YYYY-MM-DD`(KST) 절로 옮긴다. `[Unreleased]` 제목은 빈 채로 남긴다.
3. main에 반영한 뒤 그 커밋에 `git tag -a vX.Y.Z -m "init-work X.Y.Z"`로 태그를 붙이고, main과 태그를 함께 push한다.
4. push한 태그는 옮기거나 지우지 않는다. 배포 뒤 문제를 찾으면 새 PATCH 버전으로 고친다.

`tests/test_distribution.py`는 `metadata.version`이 `CHANGELOG.md`의 가장 최근 배포 절 버전과 같은지 검사한다.

## 사용 방법

```text
$init-work
```

스킬은 요청이나 현재 대화에서 이미 제공한 값을 사용하고, 다음 항목 중 빠진 것만 한 번에 하나씩 묻는다. 모든 값을 제공했어도 생성 직전 최종 확인은 생략하지 않는다.

| 순서 | 항목 | 값이 없을 때 |
|---|---|---|
| 1 | 작업 이름 | 허용하지 않음 |
| 2 | 생성 위치 — 생성기가 제안한 경로를 승인하거나 다른 경로를 입력 | 제안한 경로 사용 |
| 3 | 조사·참조 경로 | `없음` 입력 |

착수자 이름과 작업 폴더 밖의 추가 편집 허용 경로는 묻지 않는다. 착수자는 Git 사용자 이름(`git config user.name`, 없으면 `없음`)을, 추가 편집 허용 경로는 `없음`을 기본값으로 최종 확인에 보여 주고 사용자가 거기서 바꾼다. 요청이 생성 위치를 이미 밝혔으면 2번을 묻지 않는다. 읽거나 참조할 대상으로 언급한 경로는 생성 위치로 보지 않는다. 생성기를 직접 실행할 때 전달된 빈 문자열, 공백, `none`, `없음`도 모두 `없음`으로 저장된다. 제공한 내용만으로 목적과 기대 결과가 불명확하면 작업 요약을 한 번 더 묻는다. 참조 경로는 추가 편집 권한으로 간주하지 않는다. 전역용은 저장소 전체가 작업 폴더이므로 추가 편집 허용 경로를 보여 주지 않고 `없음`으로 저장한다.

최종 확인은 정해진 형식 하나로 실제 절대 경로, 템플릿(전역용/서브용), 입력값과 기본값, `git init`·만들 폴더·`info/exclude`에 추가할 줄 같은 부수 효과를 보여 주고, 승인을 받은 뒤에만 생성한다. 경고(`git init` 위치 바로 아래의 다른 저장소, Git이 무시하는 커밋 대상 문서)는 있을 때만 보여 준다. 생성 위치에 7개 문서 중 하나가 이미 있거나 `evidence`가 실제 폴더가 아니면, 또는 생성 위치까지의 경로에서 새로 만들 첫 폴더가 기존 폴더와 대소문자나 끝의 `s`만 다르면 최종 확인 전에 먼저 묻는다. 기존 파일은 사용자가 그 질문에 답해 지정한 것만, 지정한 이름으로 옮기고 지우지 않는다. 옮긴 뒤에는 같은 위치를 직접 입력 방식으로 다시 판정하므로 파일을 옮겼다고 생성 위치가 바뀌지 않는다. 그 밖에는 승인 전에 아무것도 만들지 않는다. 거절하면 아무것도 바꾸지 않고 무엇을 바꿀지 묻는다. 위치를 바꿔 저장소 루트가 달라지면 참조 경로를 다시 묻고 추가 편집 허용 경로는 `없음`으로 되돌린다.

## 자동 생성값

| 값 | 생성 규칙 |
|---|---|
| `TASK_SLUG` | 자동 서브용 폴더 이름에만 쓴다. 기본은 현재 브랜치의 마지막 마디(`docs/singo-flow` → `singo-flow`, 앞의 날짜 접두(`YYYY-MM-DD-` 또는 6~8자리 숫자)는 뗀다). 기본 브랜치(`main`·`master` 등)이거나 브랜치 이름에서 얻을 수 없을 때만 만든다: 핵심 주제를 영어 1~2단어로 표현한 소문자 kebab-case. 주제 구분에 꼭 필요할 때만 3단어 사용. 전체 작업명 번역과 일반적인 작업 동사(`organize`, `improve`, `implement`)는 생략 |
| `TASK_SUMMARY` | 작업 내용과 기대 결과를 설명하는 한국어 1~2문장 |
| `START_DATE` | 한국 현지 날짜 `YYYY-MM-DD` |
| `BASELINE_DATETIME` | 한국 현지 시각 `YYYY-MM-DD HH:mm` |
| `INITIAL_NEXT_ACTION` | 참조 경로가 있으면 적용 지침·진입 문서 조사, 없으면 작업 단위·완료 기준 구체화 |

## 생성 위치와 결과

| 방식 | 조건 | 생성 위치 | 템플릿 |
|---|---|---|---|
| 자동 | 실행 위치의 Git 저장소 루트에 `CLAUDE.md` 또는 `AGENTS.md`가 있고, 작업 폴더를 가장 많이 가진 폴더가 하나 있음 | `<저장소 루트>/<그 폴더>/<task-slug>/`. 그 폴더의 작업 폴더 과반이 날짜 접두를 쓰면 `YYYY-MM-DD-<task-slug>/` | 서브용 |
| 자동 | 루트에 두 파일 중 하나가 있고, 작업 폴더를 가진 폴더가 없거나 여러 폴더가 동률 | `<저장소 루트>/docs/YYYY-MM-DD-<task-slug>/` | 서브용 |
| 자동 | 저장소 루트에 두 파일이 모두 없음 | `<저장소 루트>/` | 전역용 |
| 자동 | 실행 위치가 Git 저장소가 아님 | 실행 위치(`git init` 후) | 전역용 |
| 직접 입력 | Git 저장소 루트 | 입력 경로 | 전역용 |
| 직접 입력 | Git 저장소 안의 하위 폴더(없으면 생성) | 입력 경로 | 서브용 |
| 직접 입력 | Git 저장소 밖(없으면 생성) | 입력 경로(`git init` 후) | 전역용 |

작업 폴더는 저장소 루트에서 두 단계 아래(`<저장소 루트>/<폴더>/<작업 폴더>/`)에 있고 `PROGRESS.md`·`ROADMAP.md`·`decisions.md`를 모두 가진 폴더다. 숨김 폴더, `node_modules`, 링크는 살피지 않고, 자기 `.git`을 가진 다른 저장소(중첩 저장소·서브모듈)는 부모 폴더로도 작업 폴더로도 세지 않는다. 이미 작업 폴더를 모아 둔 저장소에서는 새 작업도 그 옆에 같은 이름 방식으로 만든다. 그렇게 정한 위치가 이미 다른 Git 저장소의 루트이거나 링크이면 자동 방식은 그곳에 만들지 않고 오류로 중지하므로 경로를 직접 입력한다.

실행 위치는 에이전트 세션의 작업 디렉터리다. 직접 입력한 경로는 앞뒤 따옴표를 떼고 `\`와 `/`를 모두 허용하며 `~`는 홈 폴더로 확장한다. 환경 변수는 확장하지 않고, 상대 경로는 실행 위치 기준으로 해석한다. 기존 파일, `.git` 내부, 중간 구성요소가 파일인 경로는 거부한다. 홈 폴더와 드라이브 루트는 `git init` 위치나 전역용 생성 위치로 쓰지 않는다. `YYYY-MM-DD`는 착수일과 같은 KST 날짜다.

슬러그를 만들 때의 폴더명 예: `로그 레벨 조정` → `log-level`, `문서 구조 정리` → `documentation`, `사용자 인증 토큰 갱신 기능 개선` → `token-refresh`. 상세 의미는 작업명과 요약에 보존한다. 글자 잘라내기나 알아보기 어려운 약어로 줄이지 않는다. 이름이 충돌하면 임의 접미사를 붙이지 않고 사용자에게 확인한다.

```text
<생성 위치>/
├── AGENTS.md
├── CLAUDE.md
├── README.md
├── ROADMAP.md
├── PROGRESS.md
├── decisions.md
└── evidence/
    └── README.md
```

원본 템플릿은 스킬 폴더의 `assets/task-template/`에 있으며 생성 결과에는 스킬 문서나 실행 스크립트가 포함되지 않는다. 7개 문서 중 하나라도 이미 있으면 덮어쓰지 않고 아무것도 바꾸지 않은 채 중지하며, 다른 경로로 조용히 우회하지 않는다. 생성 폴더가 이미 있어도(빈 폴더 포함) 7개 문서가 없으면 그 안에 생성한다. 상위 경로나 `evidence`가 일반 파일이거나 `evidence`가 링크이면 중지한다. 사전 검사를 통과한 뒤 쓰기 도중 실패하면 되돌리지 않고 이번 실행이 만든 항목을 `created:` 줄로 보고한다.

알려진 결과: GitHub·GitLab에서 `README.md`와 함께 만든 저장소나 `uv init`처럼 루트에 `README.md`를 만드는 새 프로젝트에서는 루트 생성(자동 전역용, 직접 입력한 저장소 루트)이 기존 `README.md`와 충돌한다. `--plan`이 이를 `conflicts`로 미리 알리므로 스킬은 최종 확인 전에 기존 파일을 옮길지 다른 경로를 쓸지 묻는다. `docs/`를 문서 사이트 원본으로 쓰는 저장소에서는 자동 서브용 문서가 사이트 빌드에 포함될 수 있으므로, 최종 확인에서 경로를 보고 필요하면 직접 입력한다.

## 기본 코어 문서 역할

- `README.md`는 업무 개요·문서 지도·작업 범위·팀 규칙의 공통 진입점이다.
- 서브용 `AGENTS.md`는 로컬 에이전트 운용 지침이며 `CLAUDE.md`는 `@AGENTS.md` 한 줄로 연결한다. 생성기는 생성 위치를 실제로 담는 저장소(중첩 저장소·서브모듈 포함)의 Git `info/exclude`에 두 파일의 정확한 경로를 특수문자를 이스케이프해 추가한다. 기존 제외 규칙과 `.gitignore`는 유지하며 연결된 worktree도 지원한다. 서브용 로컬 지침은 커밋하지 않는다.
- 전역용 `AGENTS.md`와 `CLAUDE.md`는 프로젝트 공식 에이전트 지침이며 나머지 5개 문서와 함께 커밋한다. `info/exclude`에 등록하지 않는다.
- 생성 결과는 공통 산출물 5개와 에이전트 지침 2개다. 커밋 대상 문서가 Git 무시 대상이면 최종 확인에서 경고하며 `.gitignore`는 바꾸지 않는다.
- 작업 내용·하위 트랙이 늘어나면 README의 확장 규칙에 따라 결정과 영향 기록 → 기존 ID·완료 이력 보존 → 범위·완료 기준·의존성·실행 순서 갱신을 수행한다. 편집 허용 경로는 자동으로 늘어나지 않는다. 세부 문서는 필요할 때 만들고 문서 지도에 연결한다.

- `ROADMAP.md`는 “지금 어디까지 왔고, 무엇을 어떤 순서로 진행하며, 나는 무엇을 하면 되는가”를 보여주는 한 장 브리핑이다.
- `PROGRESS.md`는 작업 ID별 상세 상태, 완료 기준, 결과, 증거와 다음 행동을 관리하는 SSOT다.
- 상세 상태를 먼저 `PROGRESS.md`에 갱신하고, 단계·순서·게이트·현재 행동이 바뀌면 `ROADMAP.md` 요약과 `PROGRESS 기준일`을 함께 맞춘다.
- ROADMAP의 순서 표는 항상 유지한다. 분기·병렬·게이트·원복 경로가 생길 때만 표 아래에 같은 작업 ID를 쓰는 Mermaid `flowchart`를 추가한다.

## 생성기 직접 실행

자동 생성값을 직접 준비할 수 있을 때만 사용한다. `<skill-dir>`는 실제로 로드한 `SKILL.md`가 있는 폴더의 절대 경로이고, `<run-dir>`는 자동 판정과 상대 경로 해석의 기준인 실행 위치다. 직접 입력 방식이면 `--target`에 입력한 경로를 그대로 넘기고, 자동 방식이면 `--target`을 생략한다. 먼저 `--plan`으로 판정 결과(JSON)를 확인하고, 출력된 `fingerprint`를 `--confirm`에 넘겨 생성한다. 그 사이 판정이나 경고가 바뀌면 생성기는 아무것도 바꾸지 않고 중지한다. Windows PowerShell과 macOS 셸에서 같은 `uv run` 명령을 사용한다.

```text
uv run "<skill-dir>/scripts/create_task.py" --plan --run-dir "<run-dir>" --target '<PATH>' --task-slug '<TASK_SLUG>'
uv run "<skill-dir>/scripts/create_task.py" --run-dir "<run-dir>" --target '<PATH>' --task-slug '<TASK_SLUG>' --task-name '<TASK_NAME>' --task-summary '<TASK_SUMMARY>' --start-name '<START_NAME>' --reference-paths '<REFERENCE_PATHS_OR_NONE>' --additional-edit-scope '<ADDITIONAL_EDIT_SCOPE_OR_NONE>' --confirm '<fingerprint>'
```

`--task-slug`는 자동 서브용 폴더 이름에만 쓰이며, 생략하면 현재 브랜치에서 유도한다. 유도할 수 없으면 `task slug is required` 오류로 알린다. `--plan`과 생성에는 같은 `--target`·`--task-slug`를 넘겨야 판정이 같아진다.

판정 JSON에는 배치와 부수 효과 외에 다음 값이 들어 있다. `fingerprint`는 부수 효과와 경고(`nested_repositories`·`ignored_documents`·`similar_directories`)를 함께 담으므로, 승인한 뒤 새 경고가 생기면 생성 단계가 `placement changed since confirmation`으로 중지한다. 아래 표에서 `similar_directories`를 뺀 값은 `fingerprint`에 포함되지 않는다.

| 키 | 값 |
|---|---|
| `conflicts` | 생성 위치에 이미 있는 문서, 그리고 실제 폴더가 아닌 `evidence`(파일이나 링크이면 그 아래는 살피지 않는다). 비어 있지 않으면 생성은 중지된다 |
| `similar_directories` | 생성 위치까지의 경로에서 새로 만들 첫 폴더와 대소문자나 끝의 `s`만 다른 기존 폴더. 생성 위치가 이미 있으면 비어 있다 |
| `convention` | 자동 서브용에서 따른 관례(`parent`·`dated`·`source`·`workspaces`·`candidates`). 그 밖의 경우 `null` |
| `branch`, `slug`, `slug_source` | 현재 브랜치, 폴더 이름에 쓴 슬러그와 그 출처(`option`·`branch`) |
| `git_user_name` | 저장소에서 보이는 `git config user.name`. 없으면 `null` |

출력은 UTF-8 JSON이다. PowerShell에서 한글 경로가 깨져 보이면 실행 전에 `[Console]::OutputEncoding = [System.Text.Encoding]::UTF8`을 설정한다.

## 템플릿 토큰

| 토큰 | 값 |
|---|---|
| `{{TASK_NAME}}` | 사람이 읽는 작업명 |
| `{{START_NAME}}` | 착수자 이름 또는 `없음` |
| `{{TASK_SUMMARY}}` | 작업 내용과 기대 결과를 담은 요약 |
| `{{WORK_FOLDER}}` | 편집 허용 범위의 작업 폴더. 서브용은 저장소 루트 기준 상대 경로, 전역용은 `저장소 전체(저장소 루트 아래 모든 경로)` |
| `{{AGENT_INSTRUCTIONS_POLICY}}` | 템플릿 `README.md`의 에이전트 지침 커밋 정책 문장(전역용은 커밋, 서브용은 로컬 전용) |
| `{{START_DATE}}` | 착수일 `YYYY-MM-DD` |
| `{{BASELINE_DATETIME}}` | 한국 현지 기준 일시 `YYYY-MM-DD HH:mm` |
| `{{REFERENCE_PATHS_OR_NONE}}` | 조사·참조 대상 경로 또는 `없음` |
| `{{ADDITIONAL_EDIT_SCOPE_OR_NONE}}` | 작업 폴더 밖의 편집 허용 경로 또는 `없음`(전역용은 항상 `없음`) |
| `{{INITIAL_NEXT_ACTION}}` | 참조 경로 유무에 따라 파생한 최초 다음 행동 |

템플릿 토큰을 추가하거나 제거할 때는 `skills/init-work/` 아래의 `SKILL.md`·`scripts/create_task.py`와 테스트를 함께 갱신한다. `AGENTS.md`는 `variants/global/`과 `variants/sub/`에 변형별로 두고 나머지 문서는 공유한다. 변형 폴더에 같은 경로의 파일이 있으면 공유 파일 대신 사용한다. 미치환 토큰 검사와 토큰 집합 일치 검사는 두 변형 모두에 적용된다.

## 검증

관리 저장소 루트에서 실행한다.

```text
uv run --with pytest --with typer --with pydantic pytest tests -q
uv run skills/init-work/scripts/create_task.py --help
```

설치 검색은 `npx skills add . --list`로 확인하며, 표시되는 이름은 `init-work`여야 한다. 위 절차로 준비한 배포 파일만 별도 임시 Git 저장소에 로컬 설치한 뒤, 설치된 스크립트로 전역용(빈 Git 저장소 루트)과 서브용(루트에 `AGENTS.md`가 있는 저장소)을 각각 생성하여 두 경우 모두 문서 7개가 만들어지고 템플릿이 함께 배포되는지 확인한다. 설치 폴더에 `.remember/`, 관리 저장소의 `AGENTS.md`·`CLAUDE.md`, 테스트, 실제 작업 폴더, 캐시가 없는지도 확인한다. `tests/test_distribution.py`는 위 배포 파일 목록이 스킬 폴더의 실제 파일과 일치하는지 검사한다.

비공개 배포 준비나 로컬 설치 검증에서는 [CLI 문서](https://skills.sh/docs/cli#telemetry)에 따라 `DISABLE_TELEMETRY=1`을 설정한다. PowerShell에서는 실행 전에 `$env:DISABLE_TELEMETRY = '1'`을 사용한다.

생성된 작업 폴더에는 초기화 토큰이 남지 않아야 한다.
생성 결과는 선택 모듈 없이 7개 문서(공통 5개 + 로컬 지침 2개)를 포함한다.

```text
rg -n '\{\{[A-Z0-9_]+\}\}' "<생성 위치>" -g '*.md'
```
