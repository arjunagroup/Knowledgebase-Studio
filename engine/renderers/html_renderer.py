"""
KnowledgeBase Studio

HTML Renderer

Version : 0.5.0 Alpha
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
    Render an Article into HTML using the active theme.
    """

    def __init__(
        self,
        theme: Theme | None = None,
    ) -> None:

        self.theme = theme or Theme()

        self.loader = TemplateLoader(
            self.theme,
        )

    def render(
        self,
        article: Article,
    ) -> str:

        template = self.loader.get_template(
            "article.html",
        )

        return template.render(
            article=article,
        )

    def render_to_file(
        self,
        article: Article,
        output_file: str | Path,
    ) -> None:

        html = self.render(article)

        output = Path(output_file)

        output.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        output.write_text(
            html,
            encoding="utf-8",
        )