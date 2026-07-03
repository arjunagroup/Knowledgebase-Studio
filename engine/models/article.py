"""
KnowledgeBase Studio
--------------------

Domain model representing a single article.

The Article model is the canonical representation of content within
KnowledgeBase Studio. All parsers, renderers, themes, SEO services,
and deployment providers operate on this model.

The model intentionally contains no parsing or rendering logic.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from uuid import uuid4

from engine.exceptions import MissingFieldError


@dataclass(slots=True)
class Article:
    """
    Represents a single knowledge article.
    """

    title: str
    slug: str

    description: str = ""
    author: str = ""
    category: str = ""

    tags: list[str] = field(default_factory=list)

    markdown: str = ""
    html: str = ""

    published: bool = False

    id: str = field(default_factory=lambda: str(uuid4()))

    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)

    def __post_init__(self) -> None:
        """
        Validate required fields after initialization.
        """

        self.title = self.title.strip()
        self.slug = self.slug.strip()

        if not self.title:
            raise MissingFieldError("Article title is required.")

        if not self.slug:
            raise MissingFieldError("Article slug is required.")

    @property
    def is_published(self) -> bool:
        """
        Returns the publication status.
        """
        return self.published

    def touch(self) -> None:
        """
        Update the modification timestamp.
        """
        self.updated_at = datetime.utcnow()