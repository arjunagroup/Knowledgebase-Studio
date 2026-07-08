"""
KnowledgeBase Studio

Breadcrumb Builder

Version : 0.5.0 Alpha
Author  : ArjunaGroup
License : MIT
"""

from __future__ import annotations

from engine.project import Project


class BreadcrumbBuilder:
    """
    Generates breadcrumb navigation for every article.

    The renderer can decide how to display these breadcrumbs.

    Example:

    Home
      └── Category
             └── Current Page
    """

    def __init__(self, project: Project):

        self.project = project

    def build(self, article):

        article.breadcrumbs = self.generate(article)

        return article

    def generate(self, article):

        breadcrumbs = []

        breadcrumbs.append(
            {
                "title": "Home",
                "url": "/",
            }
        )

        category = getattr(article, "category", None)

        if category:

            breadcrumbs.append(
                {
                    "title": category,
                    "url": f"/category/{self.slugify(category)}.html",
                }
            )

        breadcrumbs.append(
            {
                "title": article.title,
                "url": f"/{article.slug}.html",
            }
        )

        return breadcrumbs

    @staticmethod
    def slugify(text):

        return (
            text.lower()
            .strip()
            .replace("&", "and")
            .replace("/", "-")
            .replace(" ", "-")
        )