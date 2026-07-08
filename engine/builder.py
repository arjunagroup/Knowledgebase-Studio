"""
KnowledgeBase Studio

Build Engine

Version : 0.6.3 Alpha
Author  : ArjunaGroup
License : MIT
"""

from __future__ import annotations

from datetime import datetime

from engine.asset_pipeline import AssetPipeline
from engine.markdown_processor import MarkdownProcessor
from engine.models import BuildResult
from engine.page_builder import PageBuilder
from engine.parsers import MarkdownParser
from engine.project import Project
from engine.publishers import (
    PublisherRegistry,
    SearchPublisher,
    SitemapPublisher,
)
from engine.renderers import HtmlRenderer
from engine.theme import Theme


class BuildEngine:
    """
    Coordinates the complete build process.

    Pipeline

        Markdown
            ↓
        Parser
            ↓
        Processor
            ↓
        Page Builder
            ↓
        Renderer
            ↓
        Publishers
    """

    def __init__(
        self,
        project: Project,
        parser: MarkdownParser | None = None,
        processor: MarkdownProcessor | None = None,
        renderer: HtmlRenderer | None = None,
    ) -> None:

        self.project = project

        self.theme = Theme(
            self.project.theme
        )

        self.parser = parser or MarkdownParser()

        self.processor = (
            processor or MarkdownProcessor()
        )

        self.page_builder = PageBuilder(
            project=self.project,
        )

        self.renderer = renderer or HtmlRenderer(
            theme=self.theme,
        )

        self.assets = AssetPipeline(
            project=self.project,
            theme=self.theme,
        )

        #
        # Publisher Registry
        #

        self.publishers = PublisherRegistry()

        self.publishers.register(
            SearchPublisher(
                project=self.project,
            )
        )

        self.publishers.register(
            SitemapPublisher(
                project=self.project,
            )
        )

    def build(self) -> BuildResult:

        result = BuildResult()

        articles = []

        result.assets_copied = (
            self.assets.copy()
        )

        markdown_files = sorted(
            self.project.content.glob("*.md")
        )

        for markdown_file in markdown_files:

            result.pages_processed += 1

            try:

                article = self.parser.parse(
                    markdown_file
                )

                article = self.processor.process(
                    article
                )

                article = self.page_builder.build(
                    article
                )

                articles.append(
                    article
                )

                filename = (
                    "index.html"
                    if article.slug == "index"
                    else f"{article.slug}.html"
                )

                output_file = (
                    self.project.output / filename
                )

                self.renderer.render_to_file(
                    article,
                    output_file,
                )

                result.pages_generated += 1

            except Exception as exc:

                result.pages_failed += 1

                result.errors.append(
                    f"{markdown_file.name}: {exc}"
                )

        #
        # Publish site-wide artifacts.
        #

        for publisher in self.publishers:

            try:

                publisher.publish(
                    articles,
                )

            except Exception as exc:

                result.errors.append(
                    f"{publisher.__class__.__name__}: {exc}"
                )

        result.finished_at = datetime.utcnow()

        return result