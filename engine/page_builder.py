"""
KnowledgeBase Studio

Page Builder

Version : 0.5.0 Alpha
Author  : ArjunaGroup
License : MIT
"""

from __future__ import annotations

from engine.project import Project

from engine.toc_builder import TOCBuilder
from engine.breadcrumb_builder import BreadcrumbBuilder
from engine.seo_builder import SEOBuilder
from engine.schema_builder import SchemaBuilder
from engine.related_builder import RelatedBuilder


class PageBuilder:
    """
    Builds all page enrichments before rendering.

    The page builder acts as an orchestration layer and keeps
    BuildEngine clean.

    Future builders can simply be registered here without
    changing the build engine.
    """

    def __init__(self, project: Project):

        self.project = project

        self.toc = TOCBuilder(project)

        self.breadcrumb = BreadcrumbBuilder(project)

        self.seo = SEOBuilder(project)

        self.schema = SchemaBuilder(project)

        self.related = RelatedBuilder(project)

    def build(self, article):

        article = self.toc.build(article)

        article = self.breadcrumb.build(article)

        article = self.seo.build(article)

        article = self.schema.build(article)

        article = self.related.build(article)

        return article