"""
KnowledgeBase Studio
====================

Markdown parser implementation.
"""

from __future__ import annotations

from pathlib import Path

import yaml
from yaml import YAMLError

from engine.exceptions import (
    InvalidFrontMatterError,
    MissingFrontMatterError,
)
from engine.factories import ArticleFactory
from engine.models import Article


class MarkdownParser:
    """
    Parses Markdown files with YAML front matter
    into Article objects.
    """

    def parse(self, file_path: str | Path) -> Article:
        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(path)

        text = path.read_text(encoding="utf-8")

        if not text.startswith("---"):
            raise MissingFrontMatterError(
                f"{path.name} does not contain YAML front matter."
            )

        try:
            _, front_matter, markdown = text.split("---", 2)
        except ValueError as exc:
            raise InvalidFrontMatterError(
                f"Unable to parse YAML front matter in {path.name}."
            ) from exc

        try:
            metadata = yaml.safe_load(front_matter) or {}
        except YAMLError as exc:
            raise InvalidFrontMatterError(
                f"Invalid YAML in {path.name}."
            ) from exc

        return ArticleFactory.create(
            title=metadata.get("title", ""),
            slug=metadata.get("slug", ""),
            description=metadata.get("description", ""),
            author=metadata.get("author", ""),
            category=metadata.get("category", ""),
            tags=metadata.get("tags", []),
            markdown=markdown.strip(),
        )