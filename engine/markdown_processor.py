"""
KnowledgeBase Studio

Markdown Processor

Version : 0.3.0 Alpha
Author  : ArjunaGroup
License : MIT
"""

from __future__ import annotations

from dataclasses import replace

import markdown

from engine.models import Article


class MarkdownProcessor:
    """
    Converts an Article's Markdown content into HTML.
    """

    def __init__(self) -> None:
        self._extensions = [
            "extra",
            "tables",
            "fenced_code",
            "toc",
            "sane_lists",
        ]

    def process(self, article: Article) -> Article:
        """
        Convert Markdown into HTML.

        Returns a new Article instance with the HTML field populated.
        """

        html = markdown.markdown(
            article.markdown,
            extensions=self._extensions,
        )

        return replace(
            article,
            html=html,
        )