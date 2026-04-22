"""Smoke tests for the static blog homepage."""

from __future__ import annotations

from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
INDEX = REPO_ROOT / "site" / "index.html"
HTML = INDEX.read_text(encoding="utf-8")


def test_blog_home_page_exists():
    assert INDEX.is_file()


def test_blog_home_has_viewport_and_lang():
    assert 'name="viewport"' in HTML
    assert '<html lang="ru">' in HTML


def test_blog_home_has_header_nav_posts_footer():
    assert "<header" in HTML and "site-header" in HTML
    assert 'href="about.html"' in HTML
    assert 'id="posts"' in HTML
    assert "<footer" in HTML and "site-footer" in HTML


def test_blog_home_has_at_least_three_post_cards():
    assert HTML.count("post-card") >= 3


def test_blog_home_links_have_interaction_stylesheet_rules():
    styles = (REPO_ROOT / "site" / "styles.css").read_text(encoding="utf-8")
    assert "a:hover" in styles
    assert "a:focus-visible" in styles
    assert ".post-card:hover" in styles
    assert ".post-card:focus-visible" in styles
    assert "aria-current" in styles
