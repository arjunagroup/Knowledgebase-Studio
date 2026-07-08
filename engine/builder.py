"""
KnowledgeBase Studio

Build Engine

Version : 0.7.0 Alpha
Author  : ArjunaGroup
License : MIT
"""

from __future__ import annotations

from engine.asset_pipeline import AssetPipeline
from engine.context import BuildContext
from engine.markdown_processor import MarkdownProcessor
from engine.page_builder import PageBuilder
from engine.parsers import MarkdownParser
from engine.pipeline import BuildPipeline
from engine.project import Project
from engine.publishers import (
    PublisherRegistry,
    RSSPublisher,
    SearchPublisher,
    SitemapPublisher,
)
from engine.renderers import HtmlRenderer
from engine.stages import (
    AssetStage,
    BuildExecutionStage,
    ParseStage,
)
from engine.theme import Theme


class BuildEngine:
    """
    Orchestrates a KnowledgeBase Studio build.

    BuildEngine is intentionally lightweight. It creates the
    runtime services, assembles a BuildContext, configures the
    BuildPipeline, executes it, and returns the BuildResult.
    """

    def __init__(
        self,
        project: Project,
        parser: MarkdownParser | None = None,
        processor: MarkdownProcessor | None = None,
        renderer: HtmlRenderer | None = None,
    ) -> None:

        self.project = project
        self.theme = Theme(project.theme)

        self.parser = parser or MarkdownParser()
        self.processor = processor or MarkdownProcessor()
        self.page_builder = PageBuilder(project)
        self.renderer = renderer or HtmlRenderer(theme=self.theme)

        self.asset_pipeline = AssetPipeline(
            project=project,
            theme=self.theme,
        )

        self.publisher_registry = PublisherRegistry()
        self.publisher_registry.register(
            SearchPublisher(project=project)
        )
        self.publisher_registry.register(
            SitemapPublisher(project=project)
        )

        try:
            self.publisher_registry.register(
                RSSPublisher(project=project)
            )
        except Exception:
            # Allow older repositories without RSSPublisher.
            pass

    def build(self):
        context = BuildContext(
            project=self.project,
            theme=self.theme,
            parser=self.parser,
            processor=self.processor,
            page_builder=self.page_builder,
            renderer=self.renderer,
            asset_pipeline=self.asset_pipeline,
            publisher_registry=self.publisher_registry,
        )

        pipeline = BuildPipeline()
        pipeline.add_stage(AssetStage())
        pipeline.add_stage(ParseStage())
        pipeline.add_stage(BuildExecutionStage())
        pipeline.execute(context)

        return context.build_result
