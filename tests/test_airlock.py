"""Airlock sanitizer tests using synthetic identifiers only."""

from __future__ import annotations

import ast
from pathlib import Path

from airlock.sanitizer import AirlockSanitizer

REPO_ROOT = Path(__file__).resolve().parents[1]
NETWORK_MODULES = {"socket", "urllib", "urllib.request", "http", "http.client", "requests", "httpx"}


class TestAirlockSanitizer:
    def test_replaces_configured_synthetic_patterns(self) -> None:
        patterns = AirlockSanitizer.load_patterns(REPO_ROOT / "airlock" / "patterns.yaml")
        raw = (
            "Client SYNTH-TAX-0001 paid PERSON-ALPHA at alpha@example.test "
            "from SYNTH-ACCT-000001 phone SYNTH-TEL-000001 address ADDR-EXAMPLE-1"
        )
        sanitized, token_map = AirlockSanitizer.sanitize_text(raw, patterns)
        assert "SYNTH-TAX-0001" not in sanitized
        assert "PERSON-ALPHA" not in sanitized
        assert "alpha@example.test" not in sanitized
        assert "SYNTH-ACCT-000001" not in sanitized
        assert "SYNTH-TEL-000001" not in sanitized
        assert "ADDR-EXAMPLE-1" not in sanitized
        assert "[LOCAL_TAX_ID:1]" in sanitized
        assert token_map["[LOCAL_TAX_ID:1]"] == "SYNTH-TAX-0001"

    def test_json_and_csv_are_sanitized(self) -> None:
        patterns = AirlockSanitizer.load_patterns(REPO_ROOT / "airlock" / "patterns.yaml")
        payload = {"id": "SYNTH-TAX-0002", "email": "beta@example.test"}
        sanitized, _ = AirlockSanitizer.sanitize_json(payload, patterns)
        assert sanitized["id"] == "[LOCAL_TAX_ID:1]"
        assert sanitized["email"] == "[EMAIL:1]"

        csv_text = "id,email\nSYNTH-TAX-0003,gamma@example.test\n"
        sanitized_csv, _ = AirlockSanitizer.sanitize_csv(csv_text, patterns)
        assert "SYNTH-TAX-0003" not in sanitized_csv
        assert "gamma@example.test" not in sanitized_csv

    def test_same_value_reuses_token(self) -> None:
        patterns = AirlockSanitizer.load_patterns(REPO_ROOT / "airlock" / "patterns.yaml")
        sanitized, token_map = AirlockSanitizer.sanitize_text(
            "SYNTH-TAX-0001 and SYNTH-TAX-0001", patterns
        )
        assert sanitized == "[LOCAL_TAX_ID:1] and [LOCAL_TAX_ID:1]"
        assert len(token_map) == 1

    def test_airlock_modules_do_not_import_network_libraries(self) -> None:
        for relative in (
            "airlock/sanitizer.py",
            "airlock/workspace.py",
            "airlock/audit.py",
            "airlock/salt.py",
            "runtime/pipeline.py",
        ):
            source = (REPO_ROOT / relative).read_text(encoding="utf-8")
            tree = ast.parse(source)
            imported: set[str] = set()
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    imported.update(alias.name.split(".")[0] for alias in node.names)
                elif isinstance(node, ast.ImportFrom) and node.module:
                    imported.add(node.module.split(".")[0])
            assert imported.isdisjoint(NETWORK_MODULES), f"{relative} imports {imported & NETWORK_MODULES}"
