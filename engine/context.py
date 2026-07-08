"""
KnowledgeBase Studio

Build Context

Version : 0.7.0 Alpha
Author  : ArjunaGroup
License : MIT
"""

from __future__ import annotations

from dataclasses import dataclass
from dataclasses import field
from datetime import datetime
from typing import TYPE_CHECKING

from engine.models import BuildResult

if TYPE_CHECKING:
    from engine.asset_pipeline import AssetPipeline
    from engine.markdown_processor import MarkdownProcessor
    from engine.page_builder import PageBuilder
    from engine.parsers import MarkdownParser
    from engine.project import Project
    from engine.publishers import PublisherRegistry
    from engine.renderers import HtmlRenderer
    from engine.theme import Theme


@dataclass(slots=True)
class BuildContext:
    """
    Shared state for a single build.

    The BuildContext is the only object exchanged
    between pipeline stages. Every stage reads from
    and writes to this context instead of directly
    communicating with other stages.
    """

    #
    # Core services
    #

    project: Project

    theme: Theme

    parser: MarkdownParser

    processor: MarkdownProcessor

    page_builder: PageBuilder

    renderer: HtmlRenderer

    asset_pipeline: AssetPipeline

    publisher_registry: PublisherRegistry

    #
    # Build result
    #

    build_result: BuildResult = field(
        default_factory=BuildResult,
    )

    #
    # Pipeline state
    #

    articles: list = field(
        default_factory=list,
    )

    parsed: list = field(
        default_factory=list,
    )

    processed: list = field(
        default_factory=list,
    )

    rendered: list = field(
        default_factory=list,
    )

    #
    # Extension points
    #

    metadata: dict[str, object] = field(
        default_factory=dict,
    )

    statistics: dict[str, object] = field(
        default_factory=dict,
    )

    #
    # Timing
    #

    started_at: datetime = field(
        default_factory=datetime.utcnow,
    )

    finished_at: datetime | None = None

    #
    # Convenience helpers
    #

    def reset_pipeline_state(self) -> None:
        """
        Clear transient pipeline collections.

        Does not modify build statistics or metadata.
        """

        self.articles.clear()
        self.parsed.clear()
        self.processed.clear()
        self.rendered.clear()