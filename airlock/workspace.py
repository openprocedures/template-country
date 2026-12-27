"""Client workspace isolation.

Directory names are sha256(<local_tax_id> + local_salt). All reads and writes
must stay inside the active client's directory.
"""

from __future__ import annotations

import hashlib
import os
import re
from pathlib import Path


class ClientWorkspace:
    """Derive isolated client directories and confine every path to them."""

    HASH_PATTERN = re.compile(r"^[0-9a-f]{64}$")

    @staticmethod
    def client_hash(local_tax_id: str, local_salt: str) -> str:
        if not local_tax_id or not str(local_tax_id).strip():
            raise ValueError("local_tax_id is required to derive a client workspace.")
        if not local_salt or not str(local_salt).strip():
            raise ValueError("local_salt is required to derive a client workspace.")
        material = f"{local_tax_id}{local_salt}".encode("utf-8")
        return hashlib.sha256(material).hexdigest()

    @staticmethod
    def clients_root(repo_root: Path) -> Path:
        return Path(repo_root).resolve() / "workspace" / "clients"

    @staticmethod
    def client_root(repo_root: Path, client_hash: str) -> Path:
        if not ClientWorkspace.HASH_PATTERN.fullmatch(client_hash):
            raise ValueError("client_hash must be a lowercase SHA-256 hex digest.")
        return ClientWorkspace.clients_root(repo_root) / client_hash

    @staticmethod
    def ensure_client_dir(repo_root: Path, client_hash: str) -> Path:
        root = ClientWorkspace.client_root(repo_root, client_hash)
        (root / "drafts").mkdir(parents=True, exist_ok=True)
        return root

    @staticmethod
    def confine(client_root: Path, relative_path: str) -> Path:
        if relative_path is None or str(relative_path).strip() == "":
            raise PermissionError("A relative path inside the client workspace is required.")

        requested = Path(relative_path)
        if requested.is_absolute():
            raise PermissionError("Absolute paths are not allowed inside a client workspace.")

        root = Path(client_root).resolve()
        unresolved = root / requested
        if ".." in requested.parts:
            raise PermissionError("Path escape via '..' is not allowed.")

        resolved = unresolved.resolve()
        root_prefix = str(root) + os.sep
        if resolved != root and not str(resolved).startswith(root_prefix):
            raise PermissionError("Path escapes the active client workspace.")

        if unresolved.exists() or unresolved.is_symlink():
            real_target = Path(os.path.realpath(unresolved))
            if real_target != root and not str(real_target).startswith(root_prefix):
                raise PermissionError("Symlink escape outside the active client workspace.")

        return resolved

    @staticmethod
    def write_text(client_root: Path, relative_path: str, content: str) -> Path:
        target = ClientWorkspace.confine(client_root, relative_path)
        target.parent.mkdir(parents=True, exist_ok=True)
        # Re-check after mkdir in case a parent is a symlink.
        ClientWorkspace.confine(client_root, relative_path)
        target.write_text(content, encoding="utf-8")
        return target

    @staticmethod
    def read_text(client_root: Path, relative_path: str) -> str:
        target = ClientWorkspace.confine(client_root, relative_path)
        return target.read_text(encoding="utf-8")
