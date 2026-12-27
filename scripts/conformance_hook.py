"""Local conformance-suite hook.

The official openprocedures/conformance suite is a later-phase project and is
not wired yet. This hook runs the template's own checks and does not claim
certification.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.manifest import Manifest  # noqa: E402
from runtime.schemas import SchemaValidator  # noqa: E402


class ConformanceHook:
    """Run local template checks that stand in for the future conformance suite."""

    REQUIRED_NONEMPTY = (
        "LICENSE",
        "README.md",
        "AGENTS.md",
        "SKILL.md",
        "llms.txt",
        "TEMPLATE.md",
        "CONTRIBUTING.md",
        "GOVERNANCE.md",
        "SECURITY.md",
        "CODE_OF_CONDUCT.md",
        "SUPPORT.md",
        "docs/USER.md",
        "docs/REPOSITORY_SETTINGS.md",
        "manifest.json",
        ".well-known/mcp.json",
    )

    @staticmethod
    def check_docs() -> None:
        missing = []
        for relative in ConformanceHook.REQUIRED_NONEMPTY:
            path = REPO_ROOT / relative
            if not path.is_file() or path.stat().st_size == 0:
                missing.append(relative)
        if missing:
            raise SystemExit("Missing or empty required files: " + ", ".join(missing))

    @staticmethod
    def check_schemas_and_manifest() -> None:
        for relative in (
            "procedures/example/input.schema.json",
            "procedures/example/output.schema.json",
            "schemas/business_context.schema.json",
            "schemas/audit.schema.json",
        ):
            SchemaValidator.load(REPO_ROOT / relative)
        manifest = Manifest.load(REPO_ROOT)
        Manifest.assert_draft_only(manifest)
        if Manifest.normative_is_verified(manifest):
            raise SystemExit("Template manifest must not claim verified normative metadata.")

    @staticmethod
    def run_pytest() -> None:
        completed = subprocess.run(
            [sys.executable, "-m", "pytest", "-q"],
            cwd=REPO_ROOT,
            check=False,
        )
        if completed.returncode != 0:
            raise SystemExit(completed.returncode)

    @staticmethod
    def main() -> int:
        print(
            json.dumps(
                {
                    "hook": "local-template-conformance",
                    "external_suite": "openprocedures/conformance",
                    "external_suite_wired": False,
                    "certification_claimed": False,
                },
                indent=2,
            )
        )
        ConformanceHook.check_docs()
        ConformanceHook.check_schemas_and_manifest()
        ConformanceHook.run_pytest()
        print("Local conformance hook passed. Phase 2 certification is not claimed.")
        return 0


if __name__ == "__main__":
    raise SystemExit(ConformanceHook.main())
