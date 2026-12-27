"""Normative stub and placeholder-rule tests."""

from __future__ import annotations

from pathlib import Path

import yaml

from normative.scripts.check_normative_updates import NormativeUpdateChecker

REPO_ROOT = Path(__file__).resolve().parents[1]


class TestNormativeAndRules:
    def test_normative_checker_does_not_claim_official_verification(self) -> None:
        result = NormativeUpdateChecker.check(REPO_ROOT)
        assert result["network_access"] is False
        assert result["official_source_checked"] is False
        assert result["halt"] is True
        assert result["manifest_verification_state"] == "unverified"

    def test_example_rules_are_placeholder_and_empty(self) -> None:
        rules = yaml.safe_load(
            (REPO_ROOT / "procedures" / "example" / "rules.yaml").read_text(encoding="utf-8")
        )
        assert rules["status"] == "placeholder"
        assert rules["rules"] == []
        assert rules["calculation_implemented"] is False
