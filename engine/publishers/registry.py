"""
KnowledgeBase Studio

Publisher Registry

Version : 0.6.3 Alpha
Author  : ArjunaGroup
License : MIT
"""

from __future__ import annotations

from typing import Iterable


class PublisherRegistry:
    """
    Registry for site publishers.

    The registry maintains publisher execution order and
    executes every registered publisher.

    Example

        registry = PublisherRegistry()

        registry.register(
            SearchPublisher(project)
        )

        registry.register(
            SitemapPublisher(project)
        )

        registry.publish(articles)
    """

    def __init__(self) -> None:

        self._publishers = []

    def register(
        self,
        publisher,
    ) -> None:
        """
        Register a publisher.

        Publishers execute in the order they are registered.
        """

        self._publishers.append(
            publisher,
        )

    def publish(
        self,
        articles,
    ) -> None:
        """
        Execute every registered publisher.
        """

        for publisher in self._publishers:

            publisher.publish(
                articles,
            )

    def __iter__(
        self,
    ) -> Iterable:

        return iter(
            self._publishers,
        )

    def __len__(
        self,
    ) -> int:

        return len(
            self._publishers,
        )