"""
KnowledgeBase Studio

Build Execution Stage

Version : 0.7.0 Alpha
Author  : ArjunaGroup
License : MIT
"""

from __future__ import annotations

from engine.context import BuildContext

from .base import BuildStage


class BuildExecutionStage(BuildStage):
    """
    Final stage of the build.

    Executes all registered publishers using the
    processed articles from the BuildContext.
    """

    def execute(
        self,
        context: BuildContext,
    ) -> None:

        context.publisher_registry.publish(
            context.articles,
        )