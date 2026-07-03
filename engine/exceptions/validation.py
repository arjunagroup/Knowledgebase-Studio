"""
KnowledgeBase Studio
--------------------

Domain-specific validation exceptions.

These exceptions are raised whenever domain objects fail validation.
"""

from __future__ import annotations


class KnowledgeBaseStudioError(Exception):
    """Base exception for all KnowledgeBase Studio errors."""


class ValidationError(KnowledgeBaseStudioError):
    """Raised when validation of a domain object fails."""


class MissingFieldError(ValidationError):
    """Raised when a required field is missing."""


class InvalidValueError(ValidationError):
    """Raised when a field contains an invalid value."""