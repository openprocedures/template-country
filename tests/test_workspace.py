"""Client isolation tests."""

from __future__ import annotations

from pathlib import Path

import pytest

from airlock.workspace import ClientWorkspace


class TestClientWorkspace:
    def test_hash_is_sha256_of_id_plus_salt(self) -> None:
        digest = ClientWorkspace.client_hash("SYNTH-TAX-0001", "local-test-salt")
        assert len(digest) == 64
        assert digest == ClientWorkspace.client_hash("SYNTH-TAX-0001", "local-test-salt")
        assert digest != ClientWorkspace.client_hash("SYNTH-TAX-0002", "local-test-salt")
        assert digest != ClientWorkspace.client_hash("SYNTH-TAX-0001", "other-salt")

    def test_path_escape_is_rejected(self, tmp_path: Path) -> None:
        client_hash = ClientWorkspace.client_hash("SYNTH-TAX-0001", "local-test-salt")
        client_root = ClientWorkspace.ensure_client_dir(tmp_path, client_hash)
        ClientWorkspace.write_text(client_root, "drafts/ok.json", "{}\n")

        with pytest.raises(PermissionError):
            ClientWorkspace.confine(client_root, "../other-client/secret.json")
        with pytest.raises(PermissionError):
            ClientWorkspace.confine(client_root, "/tmp/escape.json")
        with pytest.raises(PermissionError):
            ClientWorkspace.write_text(client_root, "../escape.json", "nope")

    def test_symlink_escape_is_rejected(self, tmp_path: Path) -> None:
        client_hash = ClientWorkspace.client_hash("SYNTH-TAX-0001", "local-test-salt")
        client_root = ClientWorkspace.ensure_client_dir(tmp_path, client_hash)
        outside = tmp_path / "outside.txt"
        outside.write_text("secret\n", encoding="utf-8")
        link = client_root / "drafts" / "escape-link"
        link.symlink_to(outside)
        with pytest.raises(PermissionError):
            ClientWorkspace.read_text(client_root, "drafts/escape-link")
