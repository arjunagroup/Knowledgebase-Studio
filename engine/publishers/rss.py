"""
KnowledgeBase Studio

RSS Publisher

Version : 0.6.3 Alpha
Author  : ArjunaGroup
License : MIT
"""

from __future__ import annotations

from datetime import datetime, timezone
from email.utils import format_datetime
from xml.dom import minidom
from xml.etree.ElementTree import Element
from xml.etree.ElementTree import SubElement
from xml.etree.ElementTree import tostring

from .base import BasePublisher


class RSSPublisher(BasePublisher):
    """
    Generates an RSS 2.0 feed.

    Output
    ------
        rss.xml

    The feed is intentionally standards compliant and
    contains the latest published articles.
    """

    OUTPUT_FILE = "rss.xml"

    def publish(
        self,
        articles,
    ) -> None:

        rss = Element(
            "rss",
            version="2.0",
        )

        channel = SubElement(
            rss,
            "channel",
        )

        SubElement(
            channel,
            "title",
        ).text = self.project.title

        SubElement(
            channel,
            "description",
        ).text = self.project.description

        SubElement(
            channel,
            "link",
        ).text = self.project.url

        SubElement(
            channel,
            "language",
        ).text = self.project.language

        SubElement(
            channel,
            "lastBuildDate",
        ).text = format_datetime(
            datetime.now(
                timezone.utc,
            )
        )

        for article in articles:

            item = SubElement(
                channel,
                "item",
            )

            SubElement(
                item,
                "title",
            ).text = article.title

            if article.slug == "index":

                url = (
                    f"{self.project.url}/"
                    if self.project.url
                    else "/"
                )

            else:

                url = (
                    f"{self.project.url}/{article.slug}.html"
                    if self.project.url
                    else f"/{article.slug}.html"
                )

            SubElement(
                item,
                "link",
            ).text = url

            SubElement(
                item,
                "guid",
            ).text = url

            SubElement(
                item,
                "description",
            ).text = getattr(
                article,
                "description",
                "",
            )

            SubElement(
                item,
                "pubDate",
            ).text = format_datetime(
                datetime.now(
                    timezone.utc,
                )
            )

        xml = minidom.parseString(
            tostring(
                rss,
                encoding="utf-8",
            )
        ).toprettyxml(
            indent="    ",
            encoding="utf-8",
        )

        self.write_text(
            self.OUTPUT_FILE,
            xml.decode(
                "utf-8",
            ),
        )