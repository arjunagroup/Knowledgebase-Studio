"""
KnowledgeBase Studio

Build Stage

Version : 0.7.0 Alpha
Author  : ArjunaGroup
License : MIT
"""

from __future__ import annotations

from abc import ABC
from abc import abstractmethod

from engine.context import BuildContext


class BuildStage(ABC):
    """
    Base class for every pipeline stage.

    Each stage performs exactly one responsibility
    during a build.
    """

    @property
    def name(self) -> str:
        """
        Stage name.
        """

        return self.__class__.__name__

    @abstractmethod
    def execute(
        self,
        context: BuildContext,
    ) -> None:
        """
        Execute this stage.
        """

        raise NotImplementedError

    def __str__(self) -> str:

        return self.name

    def __repr__(self) -> str:

        return f"{self.__class__.__name__}()"