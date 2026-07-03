"""
KnowledgeBase Studio
====================

File:
    engine/exceptions/parser.py

Version:
    0.2.0-alpha.2

Description:
    Parser-specific exceptions used by the content parsing pipeline.
"""

from __future__ import annotations

from .validation import KnowledgeBaseStudioError


class ParserError(KnowledgeBaseStudioError):
    """
    Base class for all parser-related exceptions.
    """


class MissingFrontMatterError(ParserError):
    """
    Raised when a Markdown document does not contain
    YAML front matter.
    """


class InvalidFrontMatterError(ParserError):
    """
    Raised when YAML front matter is malformed or
    cannot be parsed.
    """