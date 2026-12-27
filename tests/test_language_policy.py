"""Language-policy checks for the English country-neutral template."""

from __future__ import annotations

import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SCAN_SUFFIXES = {".md", ".txt", ".yml", ".yaml", ".json", ".py"}
SKIP_PARTS = {".git", ".pytest_cache", "__pycache__"}

# Detection tokens only. This file is excluded from the repository scan.
CATALAN_MARKERS = (
    "l·l",
    "però",
    "també",
    "aquest",
    "aquesta",
    "això",
    "perquè",
    "gràcies",
    "si us plau",
    "documentació",
)


class LanguagePolicy:
    """Scan repository text for disallowed Catalan markers."""

    @staticmethod
    def iter_text_files(repo_root: Path) -> list[Path]:
        files: list[Path] = []
        for path in repo_root.rglob("*"):
            if not path.is_file():
                continue
            if any(part in SKIP_PARTS for part in path.parts):
                continue
            if path.name == "test_language_policy.py":
                continue
            if path.suffix.lower() in SCAN_SUFFIXES or path.name in {"llms.txt", "CODEOWNERS"}:
                files.append(path)
        return files

    @staticmethod
    def find_catalan_markers(text: str) -> list[str]:
        lowered = text.lower()
        found: list[str] = []
        for marker in CATALAN_MARKERS:
            if marker == "l·l":
                if marker in lowered:
                    found.append(marker)
                continue
            if re.search(rf"\b{re.escape(marker)}\b", lowered):
                found.append(marker)
        return found


class TestLanguagePolicy:
    def test_policy_is_documented(self) -> None:
        agents = (REPO_ROOT / "AGENTS.md").read_text(encoding="utf-8")
        contributing = (REPO_ROOT / "CONTRIBUTING.md").read_text(encoding="utf-8")
        template = (REPO_ROOT / "TEMPLATE.md").read_text(encoding="utf-8")
        for text in (agents, contributing, template):
            assert "English is the main language" in text
            assert "main local language" in text
            assert "Catalan" in text

    def test_repository_text_has_no_catalan_markers(self) -> None:
        hits: list[str] = []
        for path in LanguagePolicy.iter_text_files(REPO_ROOT):
            found = LanguagePolicy.find_catalan_markers(path.read_text(encoding="utf-8"))
            if found:
                hits.append(f"{path.relative_to(REPO_ROOT)}: {', '.join(found)}")
        assert hits == []
