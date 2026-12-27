"""Audit trail tests."""

from __future__ import annotations

from pathlib import Path

import pytest

from airlock.audit import AuditTrail
from airlock.workspace import ClientWorkspace


class TestAuditTrail:
    def test_block_contains_required_fields(self) -> None:
        block = AuditTrail.build_block(
            anonymized_input={"client_local_tax_id": "[LOCAL_TAX_ID:1]"},
            output_without_audit={"status": "placeholder"},
            rules_version="template-placeholder-0",
            human_review_checklist=["one", "two", "three"],
            verification_timestamp="2026-01-15T00:00:00Z",
        )
        AuditTrail.assert_complete(block)
        assert set(block) >= {
            "input_hash",
            "rules_version",
            "output_hash",
            "verification_timestamp",
            "human_review_checklist",
        }

    def test_checklist_length_is_enforced(self) -> None:
        with pytest.raises(ValueError):
            AuditTrail.build_block(
                anonymized_input={},
                output_without_audit={},
                rules_version="template-placeholder-0",
                human_review_checklist=["only", "two"],
            )

    def test_audit_log_rejects_raw_identifier_and_salt(self, tmp_path: Path) -> None:
        client_hash = ClientWorkspace.client_hash("SYNTH-TAX-0001", "local-test-salt")
        client_root = ClientWorkspace.ensure_client_dir(tmp_path, client_hash)
        with pytest.raises(ValueError):
            AuditTrail.append_record(
                client_root,
                {"event": "bad", "raw": "SYNTH-TAX-0001"},
                forbidden_values=["SYNTH-TAX-0001", "local-test-salt"],
            )
        path = AuditTrail.append_record(
            client_root,
            {"event": "ok", "client_workspace": client_hash},
            forbidden_values=["SYNTH-TAX-0001", "local-test-salt"],
        )
        contents = path.read_text(encoding="utf-8")
        assert "SYNTH-TAX-0001" not in contents
        assert "local-test-salt" not in contents
