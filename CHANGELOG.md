# 변경 기록

`init-work` 스킬의 버전별 변경을 기록한다. 버전은 [유의적 버전](https://semver.org/lang/ko/)을 따르고, 형식은 [Keep a Changelog](https://keepachangelog.com/ko/1.1.0/)를 참고한다. 날짜는 KST다. 버전 규칙과 배포 절차는 README의 [버전 관리](README.md#버전-관리)를 따른다.

## [Unreleased]

### 추가

- `--plan` 결과에 `conflicts`를 추가했다. 생성 위치에 7개 문서 중 이미 있는 것과 실제 폴더가 아닌 `evidence`를 승인 전에 알려, 승인 뒤 생성 단계에서 처음 중지되는 일을 없앤다. `evidence`가 파일이나 링크이면 그 아래는 살피지 않는다. `fingerprint`에는 포함하지 않는다.
- `--plan` 결과에 현재 브랜치(`branch`)와 Git 사용자 이름(`git_user_name`)을 추가했다. 둘 다 `fingerprint`에는 포함하지 않는다.
- `--task-slug`를 생략할 수 있다. 자동 서브용 폴더 이름은 현재 브랜치의 마지막 마디에서 유도하고(`docs/singo-flow` → `singo-flow`, 앞의 날짜·숫자 접두는 뗀다), 직접 입력과 전역용에는 슬러그가 필요 없다. 기본 브랜치처럼 유도할 수 없으면 `task slug is required` 오류로 알린다. 결과에 `slug`와 `slug_source`를 싣는다.
- `--plan` 결과에 `similar_directories`를 추가했다. 생성 위치까지의 경로에서 새로 만들 첫 폴더가 기존 폴더와 대소문자나 끝의 `s`만 다르면(`task/`와 `tasks/`) 그 기존 폴더를 알린다.

### 변경

- 자동 서브용 위치가 저장소의 기존 관례를 따른다. `PROGRESS.md`·`ROADMAP.md`·`decisions.md`를 가진 작업 폴더가 가장 많은 폴더가 하나 있으면 그 옆에 같은 이름 방식(날짜 접두 유무)으로 만들고, 그런 폴더가 없거나 여러 폴더가 동률이면 이전처럼 `docs/YYYY-MM-DD-<slug>/`를 쓴다. 판정 근거는 `--plan` 결과의 `convention`으로 알린다. 자기 `.git`을 가진 다른 저장소(중첩 저장소·서브모듈)는 세지 않는다. 그렇게 정한 위치가 이미 다른 Git 저장소의 루트이거나 링크이면 그곳에 만들지 않고 오류로 중지한다.
- `fingerprint`가 부수 효과와 함께 경고(`nested_repositories`·`ignored_documents`·`similar_directories`)도 담는다. 승인한 뒤 새 경고가 생기면 생성 단계가 `placement changed since confirmation`으로 중지한다. `conflicts`는 생성 단계가 직접 막으므로 담지 않는다.
- 질문 순서를 바꿨다. 작업 이름 → 생성 위치(제안한 경로를 승인하거나 다른 경로를 입력) → 참조 경로 순으로 묻는다. 경로 방식(자동/직접 입력) 질문은 없앴고, 착수자 이름과 추가 편집 허용 경로는 묻지 않고 기본값(Git 사용자 이름, `없음`)을 최종 확인에 보여 준다.
- 최종 확인을 정해진 형식 하나로 보여 주고, 경고는 있을 때만 싣는다. 입력이 그대로면 생성 직전에 `--plan`을 다시 실행하지 않는다. 기존 문서 충돌과 비슷한 이름의 폴더는 최종 확인 전에 먼저 묻는다. 충돌을 물을 때는 그 파일이 있는 저장소를 함께 알린다. 충돌하는 기존 파일은 사용자가 지정한 것만 지정한 이름으로 옮기고, 옮긴 뒤에는 같은 위치를 `--target`으로 다시 판정해 생성 위치가 바뀌지 않게 한다. 요청에서 생성 위치로 밝힌 경로만 위치로 쓴다.

## [0.1.1] - 2026-10-27

### 변경

- 스킬을 저장소 루트에서 `skills/init-work/`로 옮겼다. 설치 CLI가 `SKILL.md`가 있는 폴더를 통째로 설치하므로, 이제 설치본에는 `SKILL.md`·`agents/`·`scripts/`·`assets/`만 들어간다. 관리 저장소의 `AGENTS.md`·`CLAUDE.md`, `README.md`, `CHANGELOG.md`, 테스트는 더 이상 설치되지 않는다. 설치 명령은 그대로다.
- README 설치 안내의 `OWNER/REPO` 자리표시자를 실제 저장소 URL `https://github.com/devwogns/init-work`로 바꾸고, `vX.Y.Z` 태그 주소로 특정 버전을 설치하는 방법을 추가했다.

## [0.1.0] - 2026-10-27

### 추가

- `$init-work` 호출로 작업 하나의 한국어 문서 7개(공통 5개 + 로컬 지침 `AGENTS.md`·`CLAUDE.md`)를 번들 템플릿에서 생성한다.
- 생성 위치를 자동 또는 직접 입력으로 고르고, 위치에 따라 템플릿을 정한다. 저장소 루트는 전역용(공식 지침), 저장소 안 폴더는 서브용(로컬 지침을 `info/exclude`로 Git에서 제외), 저장소가 아닌 폴더는 `git init` 뒤 전역용이다.
- 생성기는 `--plan`으로 배치·부수 효과·경고·fingerprint를 먼저 보여 주고, 같은 fingerprint를 `--confirm`에 넘겨야 생성한다.
- 부수 효과 전에 추적 중이거나 다시 포함되는 로컬 지침, 확인할 수 없는 ignore 규칙, Git 메타데이터 경로, 홈·드라이브 루트, 기존 문서를 거부한다. 실패하면 이번 실행이 만든 것을 보고하고 되돌리지 않는다.
