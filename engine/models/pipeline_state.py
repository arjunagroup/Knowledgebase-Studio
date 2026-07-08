"""
KnowledgeBase Studio

Pipeline State Model

Version : 0.7.0 Alpha
Author  : ArjunaGroup
License : MIT
"""

from __future__ import annotations

from dataclasses import dataclass
from dataclasses import field


@dataclass(slots=True)
class PipelineState:
    """
    Explicit pipeline state shared between
    build stages.

    Each stage owns one collection:

        ParseStage   -> parsed
        ProcessStage -> processed
        RenderStage  -> rendered

    The collections intentionally remain
    mutable to allow efficient in-place
    updates throughout the build.
    """

    parsed: list = field(
        default_factory=list,
    )

    processed: list = field(
        default_factory=list,
    )

    rendered: list = field(
        default_factory=list,
    )

    def clear(self) -> None:
        """
        Reset all pipeline collections.
        """

        self.parsed.clear()
        self.processed.clear()
        self.rendered.clear()