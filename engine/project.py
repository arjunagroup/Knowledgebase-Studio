"""
KnowledgeBase Studio

Project Manager

Version : 0.1.0 Alpha
Author  : ArjunaGroup
License : MIT
"""

from pathlib import Path


class Project:
    """
    Represents a KnowledgeBase Studio project.
    Handles all project directory locations.
    """

    def __init__(self, project_name: str):

        self.name = project_name

        self.root = Path("projects") / project_name

        self.config = self.root / "config"

        self.content = self.root / "content"

        self.media = self.root / "media"

        self.output = self.root / "output"

        self.data = self.root / "data"

    @property
    def site_config(self) -> Path:
        """
        Returns the site configuration file.
        """
        return self.config / "site.yaml"