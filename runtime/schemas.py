"""JSON Schema loading and validation."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator


class SchemaValidator:
    """Validate procedure inputs and outputs against local schema files."""

    @staticmethod
    def load(schema_path: Path) -> dict[str, Any]:
        data = json.loads(Path(schema_path).read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError(f"{schema_path} must contain a JSON object.")
        Draft202012Validator.check_schema(data)
        return data

    @staticmethod
    def validate(instance: Any, schema_path: Path) -> None:
        schema = SchemaValidator.load(schema_path)
        validator = Draft202012Validator(schema)
        errors = sorted(validator.iter_errors(instance), key=lambda error: list(error.path))
        if errors:
            messages = [f"{'/'.join(str(part) for part in error.path)}: {error.message}" for error in errors]
            raise ValueError("Schema validation failed: " + "; ".join(messages))
