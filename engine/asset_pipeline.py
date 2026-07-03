"""
KnowledgeBase Studio

Asset Pipeline

Version : 0.4.0 Alpha
Author  : ArjunaGroup
License : MIT
"""

from __future__ import annotations

import shutil

from engine.project import Project
from engine.theme import Theme


class AssetPipeline:
    """
    Copies theme assets into the project output directory.
    """

    def __init__(
        self,
        project: Project,
        theme: Theme,
    ) -> None:

        self.project = project
        self.theme = theme

    def copy(self) -> int:
        """
        Copy theme assets.

        Returns
        -------
        int
            Number of copied directories.
        """

        source = self.theme.assets
        destination = self.project.output / "assets"

        if not source.exists():
            return 0

        if destination.exists():
            shutil.rmtree(destination)

        shutil.copytree(
            source,
            destination,
        )

        return 1