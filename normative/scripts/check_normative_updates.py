"""Non-networking normative freshness checker.

This stub does not contact any official gazette or administration. It only
reads local manifest metadata and reports whether that metadata is verified.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.manifest import Manifest  # noqa: E402


class NormativeUpdateChecker:
    """Inspect local normative metadata without performing network access."""

    @staticmethod
    def load_registry(repo_root: Path) -> dict[str, Any]:
        path = Path(repo_root) / "normative" / "registry.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("normative/registry.json must contain a JSON object.")
        return data

    @staticmethod
    def check(repo_root: Path) -> dict[str, Any]:
        manifest = Manifest.load(repo_root)
        registry = NormativeUpdateChecker.load_registry(repo_root)
        warning = Manifest.freshness_warning(manifest)
        return {
            "network_access": False,
            "official_source_checked": False,
            "registry_verification_state": registry.get("verification_state", "unverified"),
            "manifest_verification_state": (manifest.get("normative_status") or {}).get(
                "verification_state", "unverified"
            ),
            "halt": bool(warning),
            "warning": warning,
            "message": (
                "This checker does not query official sources. A country repository "
                "must replace it with a verified local process before claiming freshness."
            ),
        }


class NormativeCli:
    """Command-line entry for the local normative stub."""

    @staticmethod
    def main() -> int:
        result = NormativeUpdateChecker.check(REPO_ROOT)
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0


if __name__ == "__main__":
    raise SystemExit(NormativeCli.main())
