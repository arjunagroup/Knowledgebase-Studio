"""
KnowledgeBase Studio

Build Engine

Version : 0.4.0 Alpha
Author  : ArjunaGroup
License : MIT
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime

from engine.asset_pipeline import AssetPipeline
from engine.markdown_processor import MarkdownProcessor
from engine.parsers import MarkdownParser
from engine.project import Project
from engine.renderers import HtmlRenderer
from engine.theme import Theme


@dataclass(slots=True)
class BuildResult:
    """
    Represents the result of a build operation.
    """

    pages_processed: int = 0
    pages_generated: int = 0
    pages_failed: int = 0

    assets_copied: int = 0

    errors: list[str] = field(default_factory=list)

    started_at: datetime = field(default_factory=datetime.utcnow)
    finished_at: datetime | None = None

    @property
    def duration(self) -> float:
        if self.finished_at is None:
            return 0.0

        return (
            self.finished_at - self.started_at
        ).total_seconds()


class BuildEngine:
    """
    Coordinates the complete build process.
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

        self.renderer = renderer or HtmlRenderer(
            theme=self.theme
        )

        self.assets = AssetPipeline(
            project=self.project,
            theme=self.theme,
        )

    def build(self) -> BuildResult:

        result = BuildResult()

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

        result.finished_at = datetime.utcnow()

        return result