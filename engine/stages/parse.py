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
    fully prepared Article objects.

    Responsibilities

    - Parse markdown
    - Process markdown
    - Build page model

    This stage intentionally does NOT
    render HTML or publish output.
    """

    def execute(
        self,
        context: BuildContext,
    ) -> None:

        result = context.build_result

        markdown_files = sorted(
            context.project.content.glob("*.md")
        )

        for markdown_file in markdown_files:

            result.pages_processed += 1

            try:

                article = context.parser.parse(
                    markdown_file,
                )

                article = context.processor.process(
                    article,
                )

                article = context.page_builder.build(
                    article,
                )

                context.articles.append(
                    article,
                )

            except Exception as exc:

                result.pages_failed += 1

                result.errors.append(
                    f"{markdown_file.name}: {exc}"
                )