"""
KnowledgeBase Studio

Theme

Version : 0.6.1 Alpha
Author  : ArjunaGroup
License : MIT
"""

from __future__ import annotations

import json
from pathlib import Path


class Theme:
    """
    Represents a KnowledgeBase Studio theme.

    Supports both legacy (0.3/0.4) and modern (0.5/0.6)
    theme.json formats.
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

        self.id = metadata.get("id", name)

        self.name = metadata.get(
            "name",
            name,
        )

        self.version = metadata.get(
            "version",
            "0.0.0",
        )

        self.author = metadata.get(
            "author",
            {},
        )

        self.description = metadata.get(
            "description",
            "",
        )

        self.license = metadata.get(
            "license",
            "",
        )

        #
        # Backward compatibility
        #

        if "minimum_engine_version" in metadata:

            self.minimum_engine_version = metadata[
                "minimum_engine_version"
            ]

        else:

            self.minimum_engine_version = (
                metadata.get(
                    "engine",
                    {},
                ).get(
                    "minimum",
                    "0.0.0",
                )
            )

        #
        # Optional sections (0.5+/0.6+)
        #

        self.layout = metadata.get(
            "layout",
            {},
        )

        self.partials = metadata.get(
            "partials",
            {},
        )

        self.components = metadata.get(
            "components",
            {},
        )

        self.features = metadata.get(
            "features",
            {},
        )

        self.asset_manifest = metadata.get(
            "assets",
            {},
        )

    @property
    def templates(self) -> Path:
        return self.root / "templates"

    @property
    def assets(self) -> Path:
        return self.root / "assets"