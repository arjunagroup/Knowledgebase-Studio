"""
KnowledgeBase Studio

Template Loader

Version : 0.5.0 Alpha
Author  : ArjunaGroup
License : MIT
"""

from __future__ import annotations

from datetime import datetime
from pathlib import Path
import re

from jinja2 import Environment
from jinja2 import FileSystemLoader
from jinja2 import Template
from jinja2 import TemplateNotFound
from jinja2 import select_autoescape

from engine.theme import Theme


class TemplateLoader:
    """
    Shared Jinja2 template loader.

    Provides a single configured Environment for all renderers
    and centralizes template loading, validation and filters.
    """

    REQUIRED_TEMPLATES = (
        "article.html",
    )

    def __init__(
        self,
        theme: Theme,
    ) -> None:

        self.theme = theme

        self._validate_theme()

        self.environment = Environment(
            loader=FileSystemLoader(self.theme.templates),
            autoescape=select_autoescape(
                enabled_extensions=("html", "xml"),
                default_for_string=True,
            ),
            trim_blocks=True,
            lstrip_blocks=True,
        )

        self._register_filters()

    def _register_filters(
        self,
    ) -> None:

        self.environment.filters["slugify"] = self.slugify
        self.environment.filters["date"] = self.format_date

    @staticmethod
    def slugify(
        value: str,
    ) -> str:

        value = value.lower().strip()

        value = re.sub(
            r"[^a-z0-9]+",
            "-",
            value,
        )

        return value.strip("-")

    @staticmethod
    def format_date(
        value,
        fmt: str = "%d %b %Y",
    ) -> str:

        if isinstance(value, datetime):
            return value.strftime(fmt)

        return str(value)

    def _validate_theme(
        self,
    ) -> None:

        templates = Path(self.theme.templates)

        if not templates.exists():
            raise FileNotFoundError(
                "Renderer Error\n\n"
                f"Missing templates directory:\n{templates}"
            )

        if not templates.is_dir():
            raise NotADirectoryError(
                "Renderer Error\n\n"
                f"Invalid templates directory:\n{templates}"
            )

        for template in self.REQUIRED_TEMPLATES:

            file = templates / template

            if not file.exists():
                raise FileNotFoundError(
                    "Renderer Error\n\n"
                    f"Theme : {self.theme.name}\n\n"
                    f"Missing template:\n{template}\n\n"
                    f"Expected:\n{file}"
                )

    def get_template(
        self,
        name: str,
    ) -> Template:

        try:
            return self.environment.get_template(name)

        except TemplateNotFound as exc:

            raise FileNotFoundError(
                "Renderer Error\n\n"
                f"Theme : {self.theme.name}\n\n"
                f"Missing template:\n{name}\n\n"
                f"Expected:\n{Path(self.theme.templates) / name}"
            ) from exc