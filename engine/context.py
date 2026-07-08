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

    The BuildContext travels through the complete
    build pipeline and provides every stage with
    access to the same project state.

    It intentionally contains data only.
    Business logic belongs inside the individual
    pipeline components.
    """

    #
    # Core objects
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
    # Build state
    #

    build_result: BuildResult = field(
        default_factory=BuildResult,
    )

    articles: list = field(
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