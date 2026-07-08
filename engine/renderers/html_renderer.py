"""
KnowledgeBase Studio

HTML Renderer

Version : 0.6.0 Alpha
Author  : ArjunaGroup
License : MIT
"""

from __future__ import annotations

from pathlib import Path

from engine.models import Article
from engine.template_loader import TemplateLoader
from engine.theme import Theme


class HtmlRenderer:
    """
    Renders an Article into HTML using the active theme.

    The renderer remains intentionally lightweight.
    Most page enrichment (SEO, TOC, schema, breadcrumbs,
    related articles, etc.) is prepared by PageBuilder.

    The renderer simply exposes those objects to Jinja.
    """

    def __init__(
        self,
        theme: Theme | None = None,
    ) -> None:

        self.theme = theme or Theme()

        self.loader = TemplateLoader(
            self.theme,
        )

    def build_context(
        self,
        article: Article,
    ) -> dict:

        return {

            "article": article,

            "seo": getattr(
                article,
                "seo",
                {},
            ),

            "schema": getattr(
                article,
                "schema",
                {},
            ),

            "toc": getattr(
                article,
                "toc",
                [],
            ),

            "breadcrumbs": getattr(
                article,
                "breadcrumbs",
                [],
            ),

            "related": getattr(
                article,
                "related",
                [],
            ),

            "theme": self.theme,

        }

    def render(
        self,
        article: Article,
    ) -> str:

        template = self.loader.get_template(
            "article.html",
        )

        context = self.build_context(
            article,
        )

        return template.render(
            **context,
        )

    def render_to_file(
        self,
        article: Article,
        output_file: str | Path,
    ) -> None:

        html = self.render(
            article,
        )

        output = Path(
            output_file,
        )

        output.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        output.write_text(
            html,
            encoding="utf-8",
        )