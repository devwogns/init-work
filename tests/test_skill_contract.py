from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Final

from generator_helpers import SCRIPT_PATH, SKILL_DIR, git_init, plan_generator

SKILL: Final = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
AGENT_CONFIG: Final = (SKILL_DIR / "agents" / "openai.yaml").read_text(
    encoding="utf-8",
)


def test_skill_uses_current_generator_options() -> None:
    # Given: the generator help text.
    help_text = subprocess.run(
        (sys.executable, str(SCRIPT_PATH), "--help"),
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
        env={**os.environ, "NO_COLOR": "1", "COLUMNS": "200"},
    ).stdout

    # When / Then: every option the skill relies on exists, and removed ones are gone.
    for option in ("--plan", "--confirm", "--run-dir", "--target", "--task-slug"):
        assert option in SKILL, option
        assert option in help_text, option
    assert "--repo-root" not in SKILL
    assert "tasks/<" not in SKILL


def test_skill_asks_name_then_location_then_references() -> None:
    # Given: the conversation contract.
    name_question = SKILL.index("작업 이름은 무엇인가요?")
    location_question = SKILL.index("다른 위치에 만들려면 경로를 입력해주세요.")
    reference_question = SKILL.index("조사하거나 참조할 경로가 있나요?")

    # When / Then: three questions in this order, and the final confirmation stays.
    assert name_question < location_question < reference_question
    assert "Never skip the final confirmation" in SKILL
    assert "아래 내용으로 생성할까요? 승인 전에는 아무것도 만들지 않습니다." in SKILL


def test_skill_defaults_values_it_no_longer_asks() -> None:
    # Given / When / Then: the removed questions are gone and their defaults are named.
    for removed in (
        "저장 경로를 자동으로 정할까요, 직접 입력할까요?",
        "착수자 이름은 무엇인가요?",
        "추가로 편집을 허용할 경로가 있나요?",
    ):
        assert removed not in SKILL, removed
    for marker in (
        "The plan's `git_user_name`; `없음` when it is null.",
        "`task slug is required`",
        "`conflicts` is not empty",
        "`similar_directories` is not empty",
        "`convention.source` is `tie`",
    ):
        assert marker in SKILL, marker


def test_skill_keeps_path_roles_file_moves_and_approval_explicit() -> None:
    # Given / When / Then: a referenced path is not a location, a conflicting file moves
    # only on the user's word and with its repository named, and the approval covers
    # the warnings as well.
    for marker in (
        "is not a location",
        "name the repository they are in (`repo_root`;",
        "only on the user's explicit answer to this question",
        "under a new name it is not hidden",
        "with `--target` set to that plan's `destination`",
        "Moved files stay where the user put them",
        "Create nothing before the user approves",
        "covers every side effect and every warning",
        "is already the root of another Git repository or is a link",
        "another Git repository (it has its own `.git`) is not counted",
        "with only that folder name replaced",
        "never the destination itself",
    ):
        assert marker in SKILL, marker


def test_skill_names_every_plan_key(
    tmp_path: Path,
    isolated_env: dict[str, str],
) -> None:
    # Given: the keys the generator prints for a plan.
    repo = tmp_path / "repo"
    git_init(repo, isolated_env)
    planned = plan_generator(repo, isolated_env)
    assert planned.returncode == 0, planned.stderr

    # When / Then: the skill names each of them, so none is silently ignored.
    for key in json.loads(planned.stdout):
        assert f"`{key}`" in SKILL, key


def test_skill_documents_confirmation_reentry_and_report() -> None:
    # Given / When / Then: the final confirmation, re-entry, and report rules are present.
    for marker in (
        "agent session's working directory",
        "never expands environment variables",
        "`nested_repositories`",
        "`ignored_documents`",
        "`repo_root` differs",
        "`created:`",
        "`baseline_datetime`",
    ):
        assert marker in SKILL, marker


def test_agent_prompt_no_longer_requires_git_repository() -> None:
    # Given / When / Then: the default prompt matches path selection.
    assert "target Git repository" not in AGENT_CONFIG
    assert "output path" in AGENT_CONFIG
