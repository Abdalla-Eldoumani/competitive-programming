"""What the index generator and the layout checker both need to know.

A solution in a language that isn't in LANGUAGES still counts. The index names
it after its extension, and the checker says so without failing.
"""

from __future__ import annotations

import os

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

LANGUAGES = {".c": "C", ".cpp": "C++", ".sh": "Bash", ".sql": "SQL", ".ts": "TypeScript"}

IMAGES = {".png", ".jpg", ".jpeg", ".gif", ".webp"}

# Allowed next to a solution but not a solution themselves.
NOTES = {".md", ".txt"}

# Build output and OS clutter. These are the only files worth failing over.
JUNK_NAMES = {".ds_store", "thumbs.db", "desktop.ini"}
JUNK_EXTS = {".exe", ".o", ".obj", ".out", ".class", ".pyc", ".gch", ".pdb", ".ilk"}


def platforms() -> list[str]:
    """Any top-level directory with a problems/ inside it, so adding a platform
    needs no code change."""
    return sorted(
        name for name in os.listdir(REPO)
        if os.path.isdir(os.path.join(REPO, name, "problems"))
    )


def kind(filename: str) -> str:
    """One of: image, notes, junk, source."""
    ext = os.path.splitext(filename)[1].lower()
    if filename.lower() in JUNK_NAMES or ext in JUNK_EXTS:
        return "junk"
    if ext in IMAGES:
        return "image"
    if ext in NOTES:
        return "notes"
    return "source"


def language(filename: str) -> str:
    """Display name for a solution file. Falls back to the extension itself
    rather than "Other", so an unlisted language still says what it is."""
    ext = os.path.splitext(filename)[1].lower()
    if ext in LANGUAGES:
        return LANGUAGES[ext]
    return ext.lstrip(".").upper() or "Unknown"
