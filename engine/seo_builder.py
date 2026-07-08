"""
KnowledgeBase Studio

SEO Builder

Version : 0.5.0 Alpha
Author  : ArjunaGroup
License : MIT
"""

from __future__ import annotations

from engine.project import Project


class SEOBuilder:
    """
    Builds SEO metadata for every page.
    """

    def __init__(self, project: Project):

        self.project = project

    def build(self, article):

        site_name = getattr(self.project, "name", "KnowledgeBase Studio")
        base_url = getattr(self.project, "url", "").rstrip("/")

        canonical = ""

        if base_url:
            if article.slug == "index":
                canonical = f"{base_url}/"
            else:
                canonical = f"{base_url}/{article.slug}.html"

        article.seo = {

            "title": article.title,

            "description": getattr(
                article,
                "description",
                "",
            ),

            "canonical": canonical,

            "robots": "index,follow",

            "site_name": site_name,

            "og": {

                "title": article.title,

                "description": getattr(
                    article,
                    "description",
                    "",
                ),

                "url": canonical,

                "type": "article",

            },

            "twitter": {

                "card": "summary_large_image",

                "title": article.title,

                "description": getattr(
                    article,
                    "description",
                    "",
                ),

            },

        }

        return article