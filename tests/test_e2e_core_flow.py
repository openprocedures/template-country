"""End-to-end integration test for the local draft-only core flow."""

from __future__ import annotations

import json
import shutil
from pathlib import Path

from airlock.audit import AuditTrail
from airlock.workspace import ClientWorkspace
from runtime.pipeline import DraftPipeline
from runtime.schemas import SchemaValidator

REPO_ROOT = Path(__file__).resolve().parents[1]


class TestEndToEndCoreFlow:
    def test_core_flow_sanitizes_isolates_halts_and_audits(self) -> None:
        # The pipeline writes under workspace/, which is git-ignored.
        case = json.loads(
            (REPO_ROOT / "tests" / "cases" / "example_placeholder_pipeline.json").read_text(
                encoding="utf-8"
            )
        )
        raw_input = json.loads((REPO_ROOT / case["input_path"]).read_text(encoding="utf-8"))
        salt = case["local_salt"]

        client_hash = ClientWorkspace.client_hash(raw_input["client_local_tax_id"], salt)
        client_root = ClientWorkspace.client_root(REPO_ROOT, client_hash)
        if client_root.exists():
            shutil.rmtree(client_root)

        result = DraftPipeline.run(REPO_ROOT, raw_input, local_salt=salt)

        assert result["client_workspace"] == client_hash
        assert result["halt_legal_applicability"] is True
        assert result["normative_warning"]["code"] == "NORMATIVE_UNVERIFIED"

        draft = result["draft"]
        for key, expected in case["expect"].items():
            if key == "halt_legal_applicability":
                continue
            assert draft[key] == expected

        SchemaValidator.validate(draft, REPO_ROOT / "procedures" / "example" / "output.schema.json")
        SchemaValidator.validate(draft["audit"], REPO_ROOT / "schemas" / "audit.schema.json")
        AuditTrail.assert_complete(draft["audit"])

        anonymized = draft["anonymized_input"]
        serialized_draft = json.dumps(draft)
        assert raw_input["client_local_tax_id"] not in serialized_draft
        assert raw_input["payload"]["contact_email"] not in serialized_draft
        assert anonymized["client_local_tax_id"].startswith("[LOCAL_TAX_ID:")

        draft_path = Path(result["draft_path"])
        assert draft_path.is_file()
        assert client_root in draft_path.parents or draft_path.parent == client_root / "drafts"

        audit_log = (client_root / "audit_log.jsonl").read_text(encoding="utf-8")
        assert audit_log.strip()
        assert raw_input["client_local_tax_id"] not in audit_log
        assert salt not in audit_log
        last_record = json.loads(audit_log.strip().splitlines()[-1])
        assert last_record["submission_attempted"] is False
        AuditTrail.assert_complete(last_record["audit"])

        business_context = json.loads((client_root / "business_context.json").read_text(encoding="utf-8"))
        SchemaValidator.validate(
            business_context, REPO_ROOT / "schemas" / "business_context.schema.json"
        )

        # Deterministic hashes for the same anonymized input and draft body
        # excluding the timestamp.
        second = DraftPipeline.run(REPO_ROOT, raw_input, local_salt=salt)
        assert second["draft"]["audit"]["input_hash"] == draft["audit"]["input_hash"]
        assert second["client_workspace"] == client_hash

        # Isolation: a sibling client directory is not the write target.
        other_hash = ClientWorkspace.client_hash("SYNTH-TAX-0099", salt)
        other_root = ClientWorkspace.client_root(REPO_ROOT, other_hash)
        assert other_root != client_root
        assert not (other_root / "drafts" / "example_placeholder_draft.json").exists()

        shutil.rmtree(client_root)
