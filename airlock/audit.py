"""Audit trail builder and JSONL writer.

Records never include raw identifiers or the local salt.
"""

from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from airlock.workspace import ClientWorkspace


class AuditTrail:
    """Build traceability blocks and append per-client audit records."""

    REQUIRED_FIELDS = (
        "input_hash",
        "rules_version",
        "output_hash",
        "verification_timestamp",
        "human_review_checklist",
    )

    @staticmethod
    def canonical_json(payload: Any) -> str:
        return json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":"))

    @staticmethod
    def sha256_hex(payload: Any) -> str:
        if isinstance(payload, (bytes, bytearray)):
            material = bytes(payload)
        elif isinstance(payload, str):
            material = payload.encode("utf-8")
        else:
            material = AuditTrail.canonical_json(payload).encode("utf-8")
        return hashlib.sha256(material).hexdigest()

    @staticmethod
    def utc_timestamp() -> str:
        return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")

    @staticmethod
    def build_block(
        anonymized_input: Any,
        output_without_audit: Any,
        rules_version: str,
        human_review_checklist: list[str],
        verification_timestamp: str | None = None,
    ) -> dict[str, Any]:
        if not isinstance(human_review_checklist, list):
            raise ValueError("human_review_checklist must be a list.")
        if not 3 <= len(human_review_checklist) <= 5:
            raise ValueError("human_review_checklist must contain 3 to 5 points.")
        if any(not isinstance(item, str) or not item.strip() for item in human_review_checklist):
            raise ValueError("Each human_review_checklist item must be a non-empty string.")
        if not rules_version or not str(rules_version).strip():
            raise ValueError("rules_version is required.")

        block = {
            "input_hash": AuditTrail.sha256_hex(anonymized_input),
            "rules_version": str(rules_version),
            "output_hash": AuditTrail.sha256_hex(output_without_audit),
            "verification_timestamp": verification_timestamp or AuditTrail.utc_timestamp(),
            "human_review_checklist": list(human_review_checklist),
        }
        AuditTrail.assert_complete(block)
        return block

    @staticmethod
    def assert_complete(block: dict[str, Any]) -> None:
        missing = [field for field in AuditTrail.REQUIRED_FIELDS if field not in block]
        if missing:
            raise ValueError(f"Audit block missing fields: {', '.join(missing)}")
        checklist = block["human_review_checklist"]
        if not isinstance(checklist, list) or not 3 <= len(checklist) <= 5:
            raise ValueError("human_review_checklist must contain 3 to 5 points.")

    @staticmethod
    def append_record(
        client_root: Path,
        event: dict[str, Any],
        forbidden_values: list[str] | None = None,
    ) -> Path:
        serialized = AuditTrail.canonical_json(event)
        for value in forbidden_values or []:
            if value and value in serialized:
                raise ValueError("Audit records must not contain raw identifiers or the local salt.")
        log_path = ClientWorkspace.confine(client_root, "audit_log.jsonl")
        with log_path.open("a", encoding="utf-8") as handle:
            handle.write(serialized + "\n")
        return log_path
