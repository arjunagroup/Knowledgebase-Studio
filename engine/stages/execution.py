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
    rendered output from the BuildContext.
    """

    def execute(
        self,
        context: BuildContext,
    ) -> None:

        #
        # Consume the explicit render output.
        # Fall back to the legacy collection while
        # the migration remains in progress.
        #
        articles = (
            context.rendered
            if context.rendered
            else context.articles
        )

        context.publisher_registry.publish(
            articles,
        )