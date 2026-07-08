"""
KnowledgeBase Studio

Render Stage

Version : 0.7.0 Alpha
Author  : ArjunaGroup
License : MIT
"""

from __future__ import annotations

from engine.context import BuildContext

from .base import BuildStage


class RenderStage(BuildStage):
    """
    Converts processed articles into
    render-ready page models.

    Rendering is intentionally isolated
    from markdown processing.
    """

    def execute(
        self,
        context: BuildContext,
    ) -> None:

        #
        # Consume explicit processed output.
        #
        source = (
            context.processed
            if context.processed
            else context.articles
        )

        rendered = []

        for article in source:

            page = context.page_builder.build(
                article,
            )

            rendered.append(
                page,
            )

        #
        # Publish explicit pipeline state.
        #
        context.rendered.clear()
        context.rendered.extend(
            rendered,
        )

        #
        # Maintain backward compatibility.
        #
        context.articles = list(
            rendered,
        )