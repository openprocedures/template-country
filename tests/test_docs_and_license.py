"""Required documentation and license presence checks."""

from __future__ import annotations

from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "LICENSE",
    "README.md",
    "TEMPLATE.md",
    "AGENTS.md",
    "SKILL.md",
    "llms.txt",
    "manifest.json",
    "CONTRIBUTING.md",
    "GOVERNANCE.md",
    "SECURITY.md",
    "CODE_OF_CONDUCT.md",
    "SUPPORT.md",
    "docs/USER.md",
    "docs/REPOSITORY_SETTINGS.md",
    ".github/CODEOWNERS",
    ".github/PULL_REQUEST_TEMPLATE.md",
    ".github/dependabot.yml",
    ".github/ISSUE_TEMPLATE/bug_report.yml",
    ".github/ISSUE_TEMPLATE/documentation.yml",
    ".github/workflows/codeql.yml",
    ".github/workflows/dependency-review.yml",
    ".well-known/mcp.json",
    "compliance/README.md",
    "compliance/01_record_of_processing_activities.md",
    "compliance/02_staff_good_practices.md",
    "compliance/03_ai_transparency_notice.md",
    "compliance/04_draft_only_and_signature_policy.md",
    "procedures/example/PROCEDURE.md",
    "procedures/example/SKILL.md",
    "procedures/example/rules.yaml",
    "procedures/example/input.schema.json",
    "procedures/example/output.schema.json",
    "airlock/README.md",
    "airlock/patterns.yaml",
    "airlock/sanitizer.py",
    "airlock/vault_policy.json",
    "integrations/README.md",
    "normative/README.md",
    "normative/registry.json",
]


class TestDocsAndLicense:
    def test_required_files_exist_and_are_non_empty(self) -> None:
        missing = []
        empty = []
        for relative in REQUIRED_FILES:
            path = REPO_ROOT / relative
            if not path.is_file():
                missing.append(relative)
            elif path.stat().st_size == 0:
                empty.append(relative)
        assert missing == []
        assert empty == []

    def test_license_is_full_mit(self) -> None:
        text = (REPO_ROOT / "LICENSE").read_text(encoding="utf-8")
        assert "MIT License" in text
        assert "Copyright (c) 2026 openprocedures" in text
        assert "Permission is hereby granted, free of charge" in text
        assert "THE SOFTWARE IS PROVIDED \"AS IS\"" in text
        assert "Apache License" not in text

    def test_agents_opens_with_draft_only(self) -> None:
        text = (REPO_ROOT / "AGENTS.md").read_text(encoding="utf-8")
        first_heading_block = text.split("## 2.", 1)[0]
        assert "Draft-only" in first_heading_block
        assert "irreversible" in first_heading_block.lower()

    def test_readme_states_mit_and_template_role(self) -> None:
        text = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
        assert "MIT" in text
        assert "template" in text.lower()
        assert "no implemented procedures" in text.lower() or "contains no implemented procedures" in text.lower()
