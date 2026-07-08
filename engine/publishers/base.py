"""
KnowledgeBase Studio

Base Publisher

Version : 0.6.1 Alpha
Author  : ArjunaGroup
License : MIT
"""

from __future__ import annotations

import json
from pathlib import Path

from engine.project import Project


class BasePublisher:
    """
    Base class for all publishers.

    Publishers generate site-wide artifacts such as:

    - search.json
    - sitemap.xml
    - rss.xml
    - robots.txt
    - manifest.json

    Subclasses are responsible for generating content.
    This class provides common file-writing utilities.
    """

    def __init__(
        self,
        project: Project,
    ) -> None:

        self.project = project

    @property
    def output_directory(self) -> Path:
        """
        Return the project's output directory.
        """

        return self.project.output

    def write_text(
        self,
        filename: str,
        content: str,
        encoding: str = "utf-8",
    ) -> Path:
        """
        Write a text file into the output directory.
        """

        output = self.output_directory / filename

        output.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        output.write_text(
            content,
            encoding=encoding,
        )

        return output

    def write_json(
        self,
        filename: str,
        data,
    ) -> Path:
        """
        Write formatted JSON into the output directory.
        """

        return self.write_text(
            filename,
            json.dumps(
                data,
                indent=2,
                ensure_ascii=False,
            ),
        )