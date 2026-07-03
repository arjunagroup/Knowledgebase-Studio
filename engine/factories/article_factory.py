"""
KnowledgeBase Studio
--------------------

Article Factory

Responsible for creating validated Article domain objects.
"""

from __future__ import annotations

from engine.models.article import Article


class ArticleFactory:
    """
    Creates Article domain objects from parsed metadata.
    """

    @staticmethod
    def create(
        *,
        title: str,
        slug: str,
        description: str = "",
        author: str = "",
        category: str = "",
        tags: list[str] | None = None,
        markdown: str = "",
    ) -> Article:
        """
        Create a validated Article instance.
        """

        return Article(
            title=title,
            slug=slug,
            description=description,
            author=author,
            category=category,
            tags=tags or [],
            markdown=markdown,
        )