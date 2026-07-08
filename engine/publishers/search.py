"""
KnowledgeBase Studio

Search Publisher

Version : 0.6.1 Alpha
Author  : ArjunaGroup
License : MIT
"""

from __future__ import annotations

from .base import BasePublisher


class SearchPublisher(BasePublisher):
    """
    Generates search.json.

    The generated index can be consumed by:

    - Pagefind
    - Lunr.js
    - MiniSearch
    - Fuse.js
    """

    OUTPUT_FILE = "search.json"

    def publish(
        self,
        articles,
    ) -> None:

        search_index = []

        for article in articles:

            search_index.append(
                {
                    "title": article.title,

                    "url": (
                        "/"
                        if article.slug == "index"
                        else f"/{article.slug}.html"
                    ),

                    "description": getattr(
                        article,
                        "description",
                        "",
                    ),

                    "author": getattr(
                        article,
                        "author",
                        "",
                    ),

                    "tags": getattr(
                        article,
                        "tags",
                        [],
                    ),

                    "category": getattr(
                        article,
                        "category",
                        "",
                    ),
                }
            )

        self.write_json(
            self.OUTPUT_FILE,
            search_index,
        )