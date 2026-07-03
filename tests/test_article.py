"""
Unit tests for the Article domain model.
"""

from datetime import datetime

import pytest

from engine.exceptions import MissingFieldError
from engine.models.article import Article


def test_article_creation():
    article = Article(
        title="My First Article",
        slug="my-first-article",
    )

    assert article.title == "My First Article"
    assert article.slug == "my-first-article"
    assert article.description == ""
    assert article.author == ""
    assert article.category == ""
    assert article.tags == []
    assert article.markdown == ""
    assert article.html == ""
    assert article.published is False
    assert article.id != ""
    assert isinstance(article.created_at, datetime)
    assert isinstance(article.updated_at, datetime)


def test_empty_title():
    with pytest.raises(MissingFieldError):
        Article(
            title="",
            slug="sample",
        )


def test_empty_slug():
    with pytest.raises(MissingFieldError):
        Article(
            title="Sample",
            slug="",
        )


def test_touch_updates_timestamp():
    article = Article(
        title="Sample",
        slug="sample",
    )

    previous = article.updated_at

    article.touch()

    assert article.updated_at >= previous