"""
KnowledgeBase Studio
--------------------

Build Engine

The BuildEngine is the top-level orchestrator. It is responsible for
constructing the BuildContext, assembling the BuildPipeline, and
executing it.

Business logic belongs to pipeline stages.
Build state belongs to BuildContext.
"""

from __future__ import annotations

from engine.context import BuildContext
from engine.pipeline import BuildPipeline

from engine.stages import (
    AssetStage,
    ParseStage,
    RenderStage,
    BuildExecutionStage,
)


class BuildEngine:
    """
    Top-level build orchestrator.
    """

    def __init__(
        self,
        project,
        page_builder,
        publisher_registry,
        build_result,
    ):
        self._project = project
        self._page_builder = page_builder
        self._publisher_registry = publisher_registry
        self._build_result = build_result

    def build(self):
        """
        Execute a complete project build.
        """

        context = BuildContext(
            project=self._project,
            page_builder=self._page_builder,
            publisher_registry=self._publisher_registry,
            build_result=self._build_result,
        )

        pipeline = BuildPipeline()

        pipeline.add_stage(AssetStage())
        pipeline.add_stage(ParseStage())
        pipeline.add_stage(RenderStage())
        pipeline.add_stage(BuildExecutionStage())

        pipeline.run(context)

        return context.build_result