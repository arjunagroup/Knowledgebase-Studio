"""
KnowledgeBase Studio

Build Pipeline

Version : 0.7.0 Alpha
Author  : ArjunaGroup
License : MIT
"""

from __future__ import annotations

from collections.abc import Iterable

from engine.context import BuildContext
from engine.stages import BuildStage


class BuildPipeline:
    """
    Executes the build pipeline.

    The pipeline coordinates an ordered collection of
    build stages. Each stage receives the shared
    BuildContext and performs a single responsibility.

    Example

        pipeline = BuildPipeline()

        pipeline.add_stage(
            AssetStage()
        )

        pipeline.add_stage(
            ParseStage()
        )

        pipeline.execute(
            context,
        )
    """

    def __init__(self) -> None:

        self._stages: list[BuildStage] = []

    def add_stage(
        self,
        stage: BuildStage,
    ) -> None:
        """
        Register a build stage.

        Stages execute in the order they are added.
        """

        self._stages.append(
            stage,
        )

    def execute(
        self,
        context: BuildContext,
    ) -> None:
        """
        Execute every registered stage.
        """

        for stage in self._stages:

            stage.execute(
                context,
            )

    def clear(
        self,
    ) -> None:
        """
        Remove all registered stages.
        """

        self._stages.clear()

    @property
    def stages(
        self,
    ) -> Iterable[BuildStage]:
        """
        Return registered stages.
        """

        return tuple(
            self._stages,
        )

    def __len__(
        self,
    ) -> int:
        """
        Number of registered stages.
        """

        return len(
            self._stages,
        )

    def __iter__(
        self,
    ) -> Iterable[BuildStage]:
        """
        Iterate over registered stages.
        """

        return iter(
            self._stages,
        )