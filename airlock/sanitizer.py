"""Deterministic local airlock sanitizer.

Loads country-replaceable patterns from patterns.yaml and replaces matching
personal-data strings with referential tokens. This module performs no
network access.
"""

from __future__ import annotations

import csv
import io
import json
import re
from pathlib import Path
from typing import Any

import yaml


class AirlockSanitizer:
    """Sanitize plain text, JSON, and CSV using configured local patterns."""

    DEFAULT_PATTERNS_PATH = Path(__file__).resolve().parent / "patterns.yaml"

    @staticmethod
    def load_patterns(patterns_path: Path | None = None) -> list[dict[str, Any]]:
        path = Path(patterns_path) if patterns_path else AirlockSanitizer.DEFAULT_PATTERNS_PATH
        raw = yaml.safe_load(path.read_text(encoding="utf-8"))
        if not isinstance(raw, dict) or "patterns" not in raw:
            raise ValueError(f"Pattern file {path} must contain a 'patterns' list.")
        patterns = raw["patterns"]
        if not isinstance(patterns, list) or not patterns:
            raise ValueError(f"Pattern file {path} must declare at least one pattern.")
        compiled: list[dict[str, Any]] = []
        for entry in patterns:
            if not isinstance(entry, dict):
                raise ValueError("Each pattern entry must be a mapping.")
            name = entry.get("name")
            regex = entry.get("regex")
            token_prefix = entry.get("token_prefix")
            if not name or not regex or not token_prefix:
                raise ValueError("Each pattern requires name, regex, and token_prefix.")
            compiled.append(
                {
                    "name": str(name),
                    "regex": re.compile(str(regex)),
                    "token_prefix": str(token_prefix),
                }
            )
        return compiled

    @staticmethod
    def sanitize_text(
        text: str,
        patterns: list[dict[str, Any]] | None = None,
        token_map: dict[str, str] | None = None,
    ) -> tuple[str, dict[str, str]]:
        active_patterns = patterns if patterns is not None else AirlockSanitizer.load_patterns()
        mapping = dict(token_map) if token_map is not None else {}
        reverse = {original: token for token, original in mapping.items()}
        counters: dict[str, int] = {}
        for token in mapping:
            prefix = token.rsplit(":", 1)[0] + ":"
            counters[prefix] = counters.get(prefix, 0) + 1

        sanitized = text
        for pattern in active_patterns:
            prefix = f"[{pattern['token_prefix']}:"

            def replace(match: re.Match[str], prefix: str = prefix) -> str:
                original = match.group(0)
                if original in reverse:
                    return reverse[original]
                counters[prefix] = counters.get(prefix, 0) + 1
                token = f"{prefix}{counters[prefix]}]"
                mapping[token] = original
                reverse[original] = token
                return token

            sanitized = pattern["regex"].sub(replace, sanitized)
        return sanitized, mapping

    @staticmethod
    def sanitize_json(
        payload: Any,
        patterns: list[dict[str, Any]] | None = None,
        token_map: dict[str, str] | None = None,
    ) -> tuple[Any, dict[str, str]]:
        active_patterns = patterns if patterns is not None else AirlockSanitizer.load_patterns()
        mapping = dict(token_map) if token_map is not None else {}

        def walk(value: Any) -> Any:
            nonlocal mapping
            if isinstance(value, str):
                sanitized, mapping = AirlockSanitizer.sanitize_text(
                    value, active_patterns, mapping
                )
                return sanitized
            if isinstance(value, list):
                return [walk(item) for item in value]
            if isinstance(value, dict):
                return {key: walk(item) for key, item in value.items()}
            return value

        return walk(payload), mapping

    @staticmethod
    def sanitize_csv(
        csv_text: str,
        patterns: list[dict[str, Any]] | None = None,
        token_map: dict[str, str] | None = None,
    ) -> tuple[str, dict[str, str]]:
        active_patterns = patterns if patterns is not None else AirlockSanitizer.load_patterns()
        mapping = dict(token_map) if token_map is not None else {}
        reader = csv.reader(io.StringIO(csv_text))
        output = io.StringIO()
        writer = csv.writer(output, lineterminator="\n")
        for row in reader:
            sanitized_row = []
            for cell in row:
                sanitized_cell, mapping = AirlockSanitizer.sanitize_text(
                    cell, active_patterns, mapping
                )
                sanitized_row.append(sanitized_cell)
            writer.writerow(sanitized_row)
        return output.getvalue(), mapping

    @staticmethod
    def sanitize_json_text(
        json_text: str,
        patterns: list[dict[str, Any]] | None = None,
        token_map: dict[str, str] | None = None,
    ) -> tuple[str, dict[str, str]]:
        payload = json.loads(json_text)
        sanitized, mapping = AirlockSanitizer.sanitize_json(payload, patterns, token_map)
        return json.dumps(sanitized, ensure_ascii=False, sort_keys=True, indent=2) + "\n", mapping
