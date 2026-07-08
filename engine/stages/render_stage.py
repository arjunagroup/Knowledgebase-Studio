"""
KnowledgeBase Studio

Render Stage

Version : 0.7.0 Alpha
Author  : ArjunaGroup
License : MIT
"""

from __future__ import annotations

from engine.context import BuildContext
from engine.stages.base import BuildStage


class RenderStage(BuildStage):
    """
    Render parsed articles into HTML pages.

    Currently this stage delegates rendering to the existing
    PageBuilder. It stores the rendered pages inside the
    BuildContext metadata so later stages can consume them.

    Future commits will move additional rendering logic here.
    """

    def execute(
        self,
        context: BuildContext,
    ) -> None:

        pages = []

        for article in context.articles:
            page = context.page_builder.build(article)
            pages.append(page)

        context.metadata["pages"] = pages