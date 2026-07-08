"""
KnowledgeBase Studio

Table of Contents Builder

Version : 0.5.0 Alpha
Author  : ArjunaGroup
License : MIT
"""

from __future__ import annotations

import re

from engine.project import Project


class TOCBuilder:
    """
    Generates a hierarchical Table of Contents from article headings.

    Supported headings:
        ## H2
        ### H3
        #### H4
        ##### H5
        ###### H6

    The generated TOC is attached to:

        article.toc

    Each item contains:

        level
        title
        anchor
    """

    HEADING_PATTERN = re.compile(
        r"<h([2-6])(?:[^>]*)id=[\"']([^\"']+)[\"'][^>]*>(.*?)</h\1>",
        re.IGNORECASE | re.DOTALL,
    )

    TAG_PATTERN = re.compile(r"<[^>]+>")

    def __init__(self, project: Project):

        self.project = project

    def build(self, article):

        article.toc = self.generate(article.content)

        return article

    def generate(self, html: str):

        toc = []

        if not html:
            return toc

        matches = self.HEADING_PATTERN.findall(html)

        for level, anchor, title in matches:

            title = self.TAG_PATTERN.sub("", title).strip()

            toc.append(
                {
                    "level": int(level),
                    "title": title,
                    "anchor": anchor,
                }
            )

        return toc