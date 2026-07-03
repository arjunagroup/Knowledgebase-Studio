"""
KnowledgeBase Studio
====================

Core engine package.

The root package intentionally does not re-export implementation
classes. Import components directly from their respective
subpackages.

Examples
--------
from engine.models import Article
from engine.parsers import MarkdownParser
"""
from __future__ import annotations

__version__ = "0.3.0-alpha"

__all__: list[str] = [
    "__version__",
]