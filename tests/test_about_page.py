"""Tests for the static blog «О себе» page."""

from __future__ import annotations

from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
ABOUT = REPO_ROOT / "site" / "about.html"
ABOUT_HTML = ABOUT.read_text(encoding="utf-8")
STYLES = (REPO_ROOT / "site" / "styles.css").read_text(encoding="utf-8")


def test_about_page_file_exists():
    assert ABOUT.is_file()


def test_about_page_links_stylesheet_and_russian_lang():
    assert 'href="styles.css"' in ABOUT_HTML
    assert '<html lang="ru">' in ABOUT_HTML


def test_about_page_has_back_nav_and_main_sections():
    assert 'href="index.html"' in ABOUT_HTML
    assert 'aria-current="page"' in ABOUT_HTML
    assert "about-page__facts" in ABOUT_HTML
    assert "about-page__lead" in ABOUT_HTML
    assert "mailto:hello@example.com" in ABOUT_HTML


def test_styles_include_active_nav_and_about_layout_rules():
    assert "aria-current" in STYLES
    assert ".about-page__facts" in STYLES
    assert ".text-button" in STYLES
