"""Check the routes and core content in a built GraphArch apex preview."""

from pathlib import Path
import re
import sys


def main():
    site = Path(sys.argv[1])
    for route in (
        "",
        "about",
        "catalog",
        "contact",
        "maturity",
        "membership",
        "method",
        "principles",
        "quadrants",
        "resources",
        "team",
    ):
        html = (site / route / "index.html").read_text(encoding="utf-8")
        assert 'name="generator" content="GraphArch"' in html, route
        assert "<h1" in html, route
        assert not re.search(r'<header[^>]*umbrella-header', html), route
        nav = re.search(r'<nav class="primary-navigation"[^>]*>(.*?)</nav>', html)
        assert nav, route
        assert re.findall(r'<a[^>]*>([^<]+)</a>', nav[1]) == [
            "About", "Quadrants", "Resources", "Membership", "Contact"
        ], route

    home = (site / "index.html").read_text(encoding="utf-8")
    for marker in (
        "project-hero-landing",
        "project-card",
        "Testimonials",
        'href="membership/"',
        'href="https://method.ekgf.org/"',
    ):
        assert marker in home, marker

    assert (site / "brand/ekgf-logo-symbol.svg").is_file()
    styles = (site / "style.css").read_text(encoding="utf-8")
    assert ".project-hero-landing" in styles and "#303f9f" in styles
    assert "#ff6f00" in styles
    assert home.count("project-card-icon") >= 10
    assert (site / "brand/omg.svg").is_file()
    assert (site / "brand/roboto.ttf").is_file()
    for icon in ("trending-up", "lightbulb", "quote"):
        assert (site / f"brand/{icon}.svg").is_file()

    quadrants = (site / "quadrants/index.html").read_text(encoding="utf-8")
    assert 'class="ekgf-quadrants"' in quadrants
    for label in ("Method", "Capability Components", "Principles", "Maturity"):
        assert f'aria-label="{label}"' in quadrants

    contact = (site / "contact/index.html").read_text(encoding="utf-8")
    assert 'href="mailto:contact@ekgf.org"' in contact


if __name__ == "__main__":
    main()
