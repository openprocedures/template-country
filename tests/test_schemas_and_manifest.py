"""Schema, manifest, and draft-only declaration tests."""

from __future__ import annotations

import json
from pathlib import Path

from jsonschema import Draft202012Validator

from runtime.manifest import Manifest
from runtime.schemas import SchemaValidator

REPO_ROOT = Path(__file__).resolve().parents[1]


class TestSchemasAndManifest:
    def test_schema_files_are_valid_json_schema(self) -> None:
        schema_paths = [
            REPO_ROOT / "procedures" / "example" / "input.schema.json",
            REPO_ROOT / "procedures" / "example" / "output.schema.json",
            REPO_ROOT / "schemas" / "business_context.schema.json",
            REPO_ROOT / "schemas" / "audit.schema.json",
        ]
        for path in schema_paths:
            schema = SchemaValidator.load(path)
            Draft202012Validator.check_schema(schema)
            text = path.read_text(encoding="utf-8")
            if "schemas/" in str(path) or path.parent.name == "schemas":
                assert "TEMPORARY" in schema.get("description", "") or "temporary" in text.lower()

    def test_manifest_declares_draft_only_and_unverified_normative_status(self) -> None:
        manifest = Manifest.load(REPO_ROOT)
        Manifest.assert_draft_only(manifest)
        assert manifest["repository"]["license"] == "MIT"
        status = manifest["normative_status"]
        assert status["verification_state"] == "unverified"
        assert status["liability_backed"] is False
        assert status["normative_version"] is None
        assert status["last_verified_source_id"] is None
        paid = manifest["capabilities"]["paid_extensions_x402"]
        assert paid["enabled"] is False
        assert paid["preflight_required"] is True
        assert paid["preflight_http_status"] == 422
        assert paid["payment_required_http_status"] == 402
        assert paid["endpoint"] is None

    def test_mcp_descriptor_has_no_submission_capability(self) -> None:
        descriptor = json.loads((REPO_ROOT / ".well-known" / "mcp.json").read_text(encoding="utf-8"))
        assert descriptor["execution_mode"] == "DRAFT_ONLY"
        assert descriptor["submission_capability"] is False
        assert descriptor["network_filing_tools"] == []
        tool_names = {tool["name"] for tool in descriptor["tools"]}
        assert "submit_filing" not in tool_names
