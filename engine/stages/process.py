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
    - Metadata enrichment
    - Content transformation

    Page construction is intentionally
    handled by RenderStage.
    """

    def execute(
        self,
        context: BuildContext,
    ) -> None:

        #
        # Consume explicit parse output.
        #
        source = (
            context.parsed
            if context.parsed
            else context.articles
        )

        processed = []

        for article in source:

            article = context.processor.process(
                article,
            )

            processed.append(
                article,
            )

        #
        # Publish explicit pipeline state.
        #
        context.processed.clear()
        context.processed.extend(
            processed,
        )

        #
        # Maintain backward compatibility.
        #
        context.articles = list(
            processed,
        )