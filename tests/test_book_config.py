"""The Jupyter Book must fail or succeed, never hang.

`myst build` downloads its theme at build time. Unpinned, it followed a release
that no longer supported the locked mystmd, and the build waited for hours.
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_book_theme_is_pinned_to_a_release():
    text = (ROOT / "myst.yml").read_text()
    site = text[text.index("\nsite:"):]
    template = re.search(r"^  template:\s*(\S+)", site, re.M)
    assert template, "pin site.template in myst.yml (docs/cicd-conventions.md)"
    assert re.search(r"(%40|@)\d+\.\d+\.\d+/", template.group(1)), "name an exact release"


def test_book_build_has_a_timeout():
    workflow = (ROOT / ".github" / "workflows" / "jupyter-book.yml").read_text()
    step = workflow.split("- name: Build MyST site", 1)[1].split("- name:", 1)[0]
    assert "timeout-minutes:" in step
