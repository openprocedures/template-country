"""Public collaboration files and secure CI workflow checks."""

from __future__ import annotations

import re
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
WORKFLOWS = REPO_ROOT / ".github" / "workflows"
PINNED_USES = re.compile(r"uses:\s+[^@\s]+@[0-9a-f]{40}\b")
UNPINNED_USES = re.compile(r"uses:\s+[^@\s]+@(?![0-9a-f]{40}\b)\S+")


class TestOssCollaboration:
    def test_collaboration_docs_cover_required_topics(self) -> None:
        contributing = (REPO_ROOT / "CONTRIBUTING.md").read_text(encoding="utf-8")
        governance = (REPO_ROOT / "GOVERNANCE.md").read_text(encoding="utf-8")
        support = (REPO_ROOT / "SUPPORT.md").read_text(encoding="utf-8")
        settings = (REPO_ROOT / "docs" / "REPOSITORY_SETTINGS.md").read_text(encoding="utf-8")

        assert "Fork" in contributing or "fork" in contributing
        assert "AI" in contributing
        assert "real client data" in contributing.lower()
        assert "Releases and versioning" in governance
        assert "Review and merge" in governance
        assert "Discussions" in support
        assert "Template checks and local conformance hook" in settings
        assert "Local conformance hook (Phase 2 suite not wired)" in settings
        assert "@acrespillo" in (REPO_ROOT / ".github" / "CODEOWNERS").read_text(encoding="utf-8")

    def test_required_ci_jobs_run_on_pull_requests_to_main(self) -> None:
        expected = {
            "ci.yml": "Template checks and local conformance hook",
            "conformance-hook.yml": "Local conformance hook (Phase 2 suite not wired)",
        }
        for filename, job_name in expected.items():
            workflow = yaml.safe_load((WORKFLOWS / filename).read_text(encoding="utf-8"))
            triggers = workflow.get("on") or workflow.get(True)
            assert "pull_request" in triggers
            branches = triggers["pull_request"].get("branches")
            assert branches == ["main"]
            job_names = [job.get("name") for job in workflow["jobs"].values()]
            assert job_name in job_names

    def test_workflows_are_least_privilege_and_sha_pinned(self) -> None:
        for path in sorted(WORKFLOWS.glob("*.yml")):
            text = path.read_text(encoding="utf-8")
            assert "pull_request_target" not in text
            workflow = yaml.safe_load(text)
            permissions = workflow.get("permissions")
            assert permissions, f"{path.name} must declare workflow permissions"
            assert permissions.get("contents") == "read"
            for match in re.finditer(r"^\s+uses:\s+\S+", text, flags=re.MULTILINE):
                line = match.group(0)
                assert PINNED_USES.search(line), f"{path.name} has an unpinned action: {line}"
            assert not UNPINNED_USES.search(text)
