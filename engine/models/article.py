"""
KnowledgeBase Studio
--------------------

Domain model representing a single article.

The Article model is the canonical representation of content within
KnowledgeBase Studio.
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

    created_at: datetime = field(
        default_factory=datetime.utcnow
    )

    updated_at: datetime = field(
        default_factory=datetime.utcnow
    )

    #
    # Enterprise metadata
    #

    seo: dict = field(default_factory=dict)

    schema: dict = field(default_factory=dict)

    toc: list = field(default_factory=list)

    breadcrumbs: list = field(default_factory=list)

    related: list = field(default_factory=list)

    def __post_init__(self) -> None:

        self.title = self.title.strip()

        self.slug = self.slug.strip()

        if not self.title:
            raise MissingFieldError(
                "Article title is required."
            )

        if not self.slug:
            raise MissingFieldError(
                "Article slug is required."
            )

    @property
    def is_published(self) -> bool:

        return self.published

    @property
    def content(self) -> str:
        """
        Backward compatibility.

        New builders expect article.content.

        Internally we continue storing HTML in
        article.html.
        """

        return self.html

    @content.setter
    def content(
        self,
        value: str,
    ) -> None:

        self.html = value

    def touch(self) -> None:

        self.updated_at = datetime.utcnow()