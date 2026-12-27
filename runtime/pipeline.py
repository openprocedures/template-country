"""Draft-only local pipeline for the template scaffold.

Core flow:
1. Load the manifest and refuse any non-draft-only configuration.
2. Sanitize input through the local airlock.
3. Derive the client workspace from sha256(<local_tax_id> + local_salt).
4. Confine every write to that workspace.
5. Validate the anonymized input.
6. Halt legal applicability when normative metadata is unverified.
7. Write a local placeholder draft and audit trail for human review.

This pipeline never submits filings and never performs network access.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import yaml

from airlock.audit import AuditTrail
from airlock.salt import LocalSalt
from airlock.sanitizer import AirlockSanitizer
from airlock.workspace import ClientWorkspace
from runtime.manifest import Manifest
from runtime.schemas import SchemaValidator


class DraftPipeline:
    """Execute the local, draft-only scaffold flow for one client."""

    EXAMPLE_PROCEDURE_DIR = Path("procedures") / "example"

    @staticmethod
    def load_rules(repo_root: Path) -> dict[str, Any]:
        path = Path(repo_root) / DraftPipeline.EXAMPLE_PROCEDURE_DIR / "rules.yaml"
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("rules.yaml must contain a mapping.")
        return data

    @staticmethod
    def default_checklist() -> list[str]:
        return [
            "Confirm the airlock replaced every local tax identifier, name, address, and bank detail.",
            "Confirm the draft is marked placeholder and contains no calculated legal result.",
            "Confirm normative metadata is unverified and no official filing was attempted.",
            "Confirm the audit block is present and the human reviewer identity is recorded locally.",
        ]

    @staticmethod
    def run(
        repo_root: Path,
        raw_input: dict[str, Any],
        local_salt: str | None = None,
    ) -> dict[str, Any]:
        repo_root = Path(repo_root).resolve()
        manifest = Manifest.load(repo_root)
        Manifest.assert_draft_only(manifest)

        salt = local_salt if local_salt is not None else LocalSalt.load(repo_root)
        local_tax_id = str(raw_input.get("client_local_tax_id") or "").strip()
        if not local_tax_id:
            raise ValueError("client_local_tax_id is required.")

        patterns = AirlockSanitizer.load_patterns(repo_root / "airlock" / "patterns.yaml")
        anonymized_input, token_map = AirlockSanitizer.sanitize_json(raw_input, patterns)

        client_hash = ClientWorkspace.client_hash(local_tax_id, salt)
        client_root = ClientWorkspace.ensure_client_dir(repo_root, client_hash)

        procedure_dir = repo_root / DraftPipeline.EXAMPLE_PROCEDURE_DIR
        SchemaValidator.validate(anonymized_input, procedure_dir / "input.schema.json")

        rules = DraftPipeline.load_rules(repo_root)
        if rules.get("status") != "placeholder":
            raise RuntimeError("The example procedure must remain a placeholder in this template.")
        if rules.get("rules"):
            raise RuntimeError("The template example procedure must not contain invented rules.")

        warning = Manifest.freshness_warning(manifest, raw_input.get("transaction_date"))
        draft_body = {
            "procedure_id": "template.example.placeholder",
            "status": "placeholder",
            "execution_mode": "DRAFT_ONLY",
            "legal_validity": "unverified",
            "calculation_performed": False,
            "submission_attempted": False,
            "client_workspace": client_hash,
            "anonymized_input": anonymized_input,
            "normative_warning": warning,
            "message": (
                "This template procedure does not calculate anything. The artifact is a "
                "local draft for pipeline verification and human review only."
            ),
        }

        checklist = DraftPipeline.default_checklist()
        audit_block = AuditTrail.build_block(
            anonymized_input=anonymized_input,
            output_without_audit=draft_body,
            rules_version=str(rules.get("rules_version") or "template-placeholder-0"),
            human_review_checklist=checklist,
        )
        draft = dict(draft_body)
        draft["audit"] = audit_block
        SchemaValidator.validate(draft, procedure_dir / "output.schema.json")

        ClientWorkspace.write_text(
            client_root,
            "business_context.json",
            json.dumps(
                {
                    "schema_status": "temporary_local_copy",
                    "canonical_source": "openprocedures/core",
                    "client_workspace": client_hash,
                    "anonymized": True,
                    "profile": {
                        "local_tax_id_token": anonymized_input.get("client_local_tax_id"),
                    },
                },
                indent=2,
                sort_keys=True,
            )
            + "\n",
        )
        ClientWorkspace.write_text(
            client_root,
            "token_map.json",
            json.dumps(token_map, indent=2, sort_keys=True) + "\n",
        )
        draft_name = "drafts/example_placeholder_draft.json"
        ClientWorkspace.write_text(
            client_root,
            draft_name,
            json.dumps(draft, indent=2, sort_keys=True) + "\n",
        )

        AuditTrail.append_record(
            client_root,
            {
                "event": "placeholder_draft_written",
                "procedure_id": "template.example.placeholder",
                "client_workspace": client_hash,
                "draft_path": draft_name,
                "execution_mode": "DRAFT_ONLY",
                "legal_validity": "unverified",
                "submission_attempted": False,
                "audit": audit_block,
            },
            forbidden_values=[local_tax_id, salt],
        )

        return {
            "client_workspace": client_hash,
            "client_root": str(client_root),
            "draft_path": str(client_root / draft_name),
            "draft": draft,
            "normative_warning": warning,
            "halt_legal_applicability": True,
        }
