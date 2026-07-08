"""
KnowledgeBase Studio

Schema Builder

Version : 0.5.0 Alpha
Author  : ArjunaGroup
License : MIT
"""

from __future__ import annotations

from engine.project import Project


class SchemaBuilder:
    """
    Generates JSON-LD schema.
    """

    def __init__(self, project: Project):

        self.project = project

    def build(self, article):

        base_url = getattr(self.project, "url", "").rstrip("/")

        if article.slug == "index":
            url = f"{base_url}/"
        else:
            url = f"{base_url}/{article.slug}.html"

        article.schema = {

            "@context": "https://schema.org",

            "@type": "Article",

            "headline": article.title,

            "url": url,

            "description": getattr(
                article,
                "description",
                "",
            ),

        }

        return article