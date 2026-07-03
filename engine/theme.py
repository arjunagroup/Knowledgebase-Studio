"""
KnowledgeBase Studio

Theme

Version : 0.4.0 Alpha
Author  : ArjunaGroup
License : MIT
"""

from __future__ import annotations

import json
from pathlib import Path


class Theme:
    """
    Represents a KnowledgeBase Studio theme.
    """

    def __init__(
        self,
        name: str = "default",
        root: str | Path = "themes",
    ) -> None:

        self.root = Path(root) / name

        if not self.root.exists():
            raise FileNotFoundError(
                f"Theme '{name}' not found."
            )

        self.theme_file = self.root / "theme.json"

        if not self.theme_file.exists():
            raise FileNotFoundError(
                f"{self.theme_file} not found."
            )

        metadata = json.loads(
            self.theme_file.read_text(
                encoding="utf-8"
            )
        )

        self.id = metadata["id"]
        self.name = metadata["name"]
        self.version = metadata["version"]
        self.author = metadata["author"]
        self.description = metadata["description"]
        self.license = metadata["license"]
        self.minimum_engine_version = metadata[
            "minimum_engine_version"
        ]

    @property
    def templates(self) -> Path:
        return self.root / "templates"

    @property
    def assets(self) -> Path:
        return self.root / "assets"