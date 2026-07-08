"""
KnowledgeBase Studio

Project Manager

Version : 0.6.2 Alpha
Author  : ArjunaGroup
License : MIT
"""

from __future__ import annotations

from pathlib import Path

import yaml


class Project:
    """
    Represents a KnowledgeBase Studio project.

    The Project object is the single source of truth for
    project configuration, filesystem locations, and
    site metadata.
    """

    def __init__(
        self,
        project_name: str,
    ) -> None:

        self.name = project_name

        self.root = Path("projects") / project_name

        self.config = self.root / "config"
        self.content = self.root / "content"
        self.media = self.root / "media"
        self.output = self.root / "output"
        self.data = self.root / "data"

        #
        # Default site metadata.
        #

        self._title = project_name
        self._description = ""
        self._url = ""
        self._language = "en"
        self._theme = "default"

        self._load_site_config()

    @property
    def site_config(self) -> Path:
        """
        Returns the project configuration file.
        """

        return self.config / "site.yaml"

    @property
    def title(self) -> str:
        """
        Site title.
        """

        return self._title

    @property
    def description(self) -> str:
        """
        Site description.
        """

        return self._description

    @property
    def url(self) -> str:
        """
        Canonical site URL.

        Example:
            https://example.com
        """

        return self._url.rstrip("/")

    @property
    def language(self) -> str:
        """
        Default site language.
        """

        return self._language

    @property
    def theme(self) -> str:
        """
        Active project theme.
        """

        return self._theme

    def _load_site_config(self) -> None:
        """
        Load project configuration from site.yaml.

        All fields are optional.
        """

        if not self.site_config.exists():
            return

        with self.site_config.open(
            "r",
            encoding="utf-8",
        ) as fp:

            config = yaml.safe_load(fp) or {}

        self._title = config.get(
            "title",
            self.name,
        )

        self._description = config.get(
            "description",
            "",
        )

        self._url = config.get(
            "url",
            "",
        )

        self._language = config.get(
            "language",
            "en",
        )

        self._theme = config.get(
            "theme",
            "default",
        )