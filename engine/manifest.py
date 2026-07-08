"""
KnowledgeBase Studio

Build Execution Stage

Version : 0.7.0 Alpha
Author  : ArjunaGroup
License : MIT
"""

from __future__ import annotations

from engine.context import BuildContext
from engine.manifest import BuildManifest

from .base import BuildStage


class BuildExecutionStage(BuildStage):
    """
    Final stage of the build.

    Executes all registered publishers and
    generates the build manifest.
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

        #
        # Execute publishers.
        #
        context.publisher_registry.publish(
            articles,
        )

        #
        # Generate build manifest.
        #
        manifest = BuildManifest(
            context.project.output,
        )

        publishers = [
            publisher.__class__.__name__
            for publisher in context.publisher_registry
        ]

        manifest.write(
            result=context.build_result,
            publishers=publishers,
        )