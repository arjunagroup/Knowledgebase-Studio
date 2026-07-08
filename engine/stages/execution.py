"""
KnowledgeBase Studio
--------------------

Build Execution Stage

Consumes the pages produced by RenderStage, executes all registered
publishers, and finalizes the BuildResult.

Rendering is intentionally not performed here.
"""

from __future__ import annotations

from engine.pipeline import PipelineStage


class BuildExecutionStage(PipelineStage):
    """
    Final build stage.

    Responsibilities
    ----------------
    - Publish generated output.
    - Finalize the BuildResult.
    - Return the BuildContext.

    Expected BuildContext
    ---------------------
    context.project
    context.pages
    context.publishers
    context.build_result
    """

    name = "execution"

    def run(self, context):
        """
        Execute all configured publishers using the rendered pages.
        """

        publishers = getattr(context, "publishers", [])

        for publisher in publishers:
            publisher.publish(context)

        result = context.build_result

        if hasattr(result, "pages_generated"):
            result.pages_generated = len(getattr(context, "pages", []))

        return context