"""Load and inspect the country-template manifest."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


class Manifest:
    """Read manifest.json and answer draft-only and freshness questions."""

    @staticmethod
    def load(repo_root: Path) -> dict[str, Any]:
        path = Path(repo_root) / "manifest.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("manifest.json must contain a JSON object.")
        return data

    @staticmethod
    def assert_draft_only(manifest: dict[str, Any]) -> None:
        repository = manifest.get("repository") or {}
        if repository.get("execution_mode") != "DRAFT_ONLY":
            raise RuntimeError("Manifest must declare execution_mode DRAFT_ONLY.")
        if repository.get("airlock_required") is not True:
            raise RuntimeError("Manifest must declare airlock_required true.")
        if repository.get("pii_retention") != "ZERO":
            raise RuntimeError("Manifest must declare pii_retention ZERO.")

    @staticmethod
    def normative_is_verified(manifest: dict[str, Any]) -> bool:
        status = manifest.get("normative_status") or {}
        if status.get("verification_state") != "verified":
            return False
        required = (
            "normative_version",
            "last_verified_source_id",
            "last_verified_date",
            "effective_from",
            "effective_to",
        )
        return all(status.get(field) not in (None, "", "unverified") for field in required)

    @staticmethod
    def freshness_warning(manifest: dict[str, Any], transaction_date: str | None = None) -> dict[str, Any] | None:
        status = manifest.get("normative_status") or {}
        if not Manifest.normative_is_verified(manifest):
            return {
                "halt": True,
                "code": "NORMATIVE_UNVERIFIED",
                "message": (
                    "Normative metadata is null or unverified. Halt before treating "
                    "any procedure output as legally applicable. Do not invent rules."
                ),
                "verification_state": status.get("verification_state", "unverified"),
                "liability_backed": status.get("liability_backed", False),
                "transaction_date": transaction_date,
            }
        effective_from = status.get("effective_from")
        effective_to = status.get("effective_to")
        if transaction_date and effective_from and effective_to:
            if transaction_date < effective_from or transaction_date > effective_to:
                return {
                    "halt": True,
                    "code": "NORMATIVE_OUTSIDE_WINDOW",
                    "message": "Transaction date is outside the verified normative window.",
                    "transaction_date": transaction_date,
                    "effective_from": effective_from,
                    "effective_to": effective_to,
                }
        if status.get("liability_backed") is True:
            return None
        return None
