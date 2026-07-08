"""
KnowledgeBase Studio

Build Result Model

Version : 0.6.1 Alpha
Author  : ArjunaGroup
License : MIT
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime


@dataclass(slots=True)
class BuildResult:
    """
    Result returned by BuildEngine.

    Stores build statistics, timings and errors.
    """

    assets_copied: int = 0

    pages_processed: int = 0

    pages_generated: int = 0

    pages_failed: int = 0

    errors: list[str] = field(
        default_factory=list
    )

    started_at: datetime = field(
        default_factory=datetime.utcnow
    )

    finished_at: datetime | None = None

    @property
    def duration(self) -> float:
        """
        Build duration in seconds.
        """

        if self.finished_at is None:
            return 0.0

        return (
            self.finished_at - self.started_at
        ).total_seconds()

    @property
    def success(self) -> bool:
        """
        True when the build completed successfully.
        """

        return (
            self.pages_failed == 0
            and len(self.errors) == 0
        )