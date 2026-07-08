"""
KnowledgeBase Studio

Parse Stage

Version : 0.7.0 Alpha
Author  : ArjunaGroup
License : MIT
"""

from __future__ import annotations

from engine.context import BuildContext

from .base import BuildStage


class ParseStage(BuildStage):
    """
    Parses project markdown files into
    Article objects.

    Responsibilities

    - Parse markdown only

    Markdown processing and page model
    construction are intentionally handled
    by ProcessStage.
    """

    def execute(
        self,
        context: BuildContext,
    ) -> None:

        result = context.build_result

        markdown_files = sorted(
            context.project.content.glob("*.md")
        )

        context.articles.clear()

        for markdown_file in markdown_files:

            result.pages_processed += 1

            try:

                article = context.parser.parse(
                    markdown_file,
                )

                context.articles.append(
                    article,
                )

            except Exception as exc:

                result.pages_failed += 1

                result.errors.append(
                    f"{markdown_file.name}: {exc}"
                )