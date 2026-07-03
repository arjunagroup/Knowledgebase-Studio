"""
KnowledgeBase Studio

Project Manager

Version : 0.4.0 Alpha
Author  : ArjunaGroup
License : MIT
"""

from __future__ import annotations

from pathlib import Path

import yaml


class Project:
    """
    Represents a KnowledgeBase Studio project.
    """

    def __init__(self, project_name: str):

        self.name = project_name

        self.root = Path("projects") / project_name

        self.config = self.root / "config"
        self.content = self.root / "content"
        self.media = self.root / "media"
        self.output = self.root / "output"
        self.data = self.root / "data"

        self._theme = "default"

        self._load_site_config()

    @property
    def site_config(self) -> Path:
        """
        Returns the site configuration file.
        """
        return self.config / "site.yaml"

    @property
    def theme(self) -> str:
        """
        Returns the configured project theme.
        """
        return self._theme

    def _load_site_config(self) -> None:
        """
        Load project configuration.
        """

        if not self.site_config.exists():
            return

        with self.site_config.open(
            "r",
            encoding="utf-8",
        ) as fp:

            config = yaml.safe_load(fp) or {}

        self._theme = config.get(
            "theme",
            "default",
        )