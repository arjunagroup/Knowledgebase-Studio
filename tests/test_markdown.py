"""
KnowledgeBase Studio
====================

File:
    tests/test_markdown_parser.py

Version:
    0.2.0-alpha.2

Description:
    Unit tests for the Markdown parser.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from engine.exceptions import (
    InvalidFrontMatterError,
    MissingFrontMatterError,
)
from engine.parsers import MarkdownParser


def test_parse_markdown_file(tmp_path: Path) -> None:
    """
    Verify a Markdown file is parsed into an Article object.
    """

    markdown_file = tmp_path / "welcome.md"

    markdown_file.write_text(
        """---
title: Welcome
slug: welcome
description: Welcome article
author: Ajay
category: Getting Started
tags:
  - email
  - smtp
---

# Welcome

KnowledgeBase Studio is awesome.
""",
        encoding="utf-8",
    )

    parser = MarkdownParser()

    article = parser.parse(markdown_file)

    assert article.title == "Welcome"
    assert article.slug == "welcome"
    assert article.description == "Welcome article"
    assert article.author == "Ajay"
    assert article.category == "Getting Started"
    assert article.tags == ["email", "smtp"]

    assert "# Welcome" in article.markdown


def test_missing_front_matter(tmp_path: Path) -> None:
    """
    Parser should reject Markdown without YAML front matter.
    """

    markdown_file = tmp_path / "invalid.md"

    markdown_file.write_text(
        "# Hello",
        encoding="utf-8",
    )

    parser = MarkdownParser()

    with pytest.raises(MissingFrontMatterError):
        parser.parse(markdown_file)


def test_invalid_yaml(tmp_path: Path) -> None:
    """
    Parser should reject malformed YAML.
    """

    markdown_file = tmp_path / "invalid_yaml.md"

    markdown_file.write_text(
        """---
title: Test
slug: [
---

Content
""",
        encoding="utf-8",
    )

    parser = MarkdownParser()

    with pytest.raises(InvalidFrontMatterError):
        parser.parse(markdown_file)