"""
KnowledgeBase Studio

Related Articles Builder

Version : 0.5.0 Alpha
Author  : ArjunaGroup
License : MIT
"""

from __future__ import annotations

from engine.project import Project


class RelatedBuilder:
    """
    Generates related article information.

    Future versions will use:

    - Tags
    - Categories
    - Semantic similarity
    - Search index

    Current implementation returns an empty list.
    """

    def __init__(self, project: Project):

        self.project = project

    def build(self, article):

        article.related = self.generate(article)

        return article

    def generate(self, article):

        return []