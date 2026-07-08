"""
KnowledgeBase Studio

Sitemap Publisher

Version : 0.6.2 Alpha
Author  : ArjunaGroup
License : MIT
"""

from __future__ import annotations

from datetime import datetime
from xml.etree.ElementTree import Element
from xml.etree.ElementTree import SubElement
from xml.etree.ElementTree import tostring
from xml.dom import minidom

from .base import BasePublisher


class SitemapPublisher(BasePublisher):
    """
    Generates sitemap.xml.
    """

    OUTPUT_FILE = "sitemap.xml"

    def publish(
        self,
        articles,
    ) -> None:

        urlset = Element(
            "urlset",
            {
                "xmlns": (
                    "http://www.sitemaps.org/"
                    "schemas/sitemap/0.9"
                )
            },
        )

        today = datetime.utcnow().date().isoformat()

        base_url = self.project.url.rstrip("/")

        for article in articles:

            url = SubElement(
                urlset,
                "url",
            )

            if article.slug == "index":

                location = (
                    f"{base_url}/"
                    if base_url
                    else "/"
                )

                priority = "1.0"

                changefreq = "weekly"

            else:

                location = (
                    f"{base_url}/{article.slug}.html"
                    if base_url
                    else f"/{article.slug}.html"
                )

                priority = "0.8"

                changefreq = "monthly"

            SubElement(
                url,
                "loc",
            ).text = location

            SubElement(
                url,
                "lastmod",
            ).text = today

            SubElement(
                url,
                "changefreq",
            ).text = changefreq

            SubElement(
                url,
                "priority",
            ).text = priority

        xml = minidom.parseString(
            tostring(
                urlset,
                encoding="utf-8",
            )
        ).toprettyxml(
            indent="    ",
            encoding="utf-8",
        )

        self.write_text(
            self.OUTPUT_FILE,
            xml.decode("utf-8"),
        )