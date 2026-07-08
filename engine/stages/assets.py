"""
KnowledgeBase Studio

Asset Stage

Version : 0.7.0 Alpha
Author  : ArjunaGroup
License : MIT
"""

from __future__ import annotations

from engine.context import BuildContext

from .base import BuildStage


class AssetStage(BuildStage):
    """
    Copies theme assets into the output
    directory.

    This stage is intentionally small and
    performs a single responsibility.
    """

    def execute(
        self,
        context: BuildContext,
    ) -> None:

        context.build_result.assets_copied = (
            context.asset_pipeline.copy()
        )