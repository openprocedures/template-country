"""Load the local salt used for client workspace hashing.

The salt is local-only. It is never committed, never written to audit logs,
and never returned in draft outputs.
"""

from __future__ import annotations

import os
from pathlib import Path


class LocalSalt:
    """Resolve the local salt from the environment or a git-ignored file."""

    ENV_VAR = "OPENPROCEDURES_LOCAL_SALT"
    FILE_NAME = ".local_salt"

    @staticmethod
    def load(repo_root: Path) -> str:
        env_value = os.environ.get(LocalSalt.ENV_VAR)
        if env_value is not None and env_value.strip():
            return env_value.strip()

        salt_path = Path(repo_root) / LocalSalt.FILE_NAME
        if salt_path.is_file():
            file_value = salt_path.read_text(encoding="utf-8").strip()
            if file_value:
                return file_value

        raise FileNotFoundError(
            "Local salt is not configured. Set OPENPROCEDURES_LOCAL_SALT "
            "or create a git-ignored .local_salt file. The salt must never "
            "be committed or logged."
        )

    @staticmethod
    def is_configured(repo_root: Path) -> bool:
        try:
            LocalSalt.load(repo_root)
        except FileNotFoundError:
            return False
        return True
