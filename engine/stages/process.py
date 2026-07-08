"""
KnowledgeBase Studio

Process Stage

Version : 0.7.0 Alpha
Author  : ArjunaGroup
License : MIT
"""

from __future__ import annotations

from engine.context import BuildContext

from .base import BuildStage


class ProcessStage(BuildStage):
    """
    Processes parsed articles.

    Responsibilities

    - Markdown processing
    - Page model construction

    Parsing is intentionally performed
    by ParseStage.
    """

    def execute(
        self,
        context: BuildContext,
    ) -> None:

        processed = []

        for article in context.articles:

            article = context.processor.process(
                article,
            )

            article = context.page_builder.build(
                article,
            )

            processed.append(
                article,
            )

        context.articles = processed