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

    assert 'class="theme-repository ekgf-site"' in home
    assert 'content="https://ekgf.org/ontology/grapharch#EkgfSiteTheme"' in home
    assert re.search(r'<div class="repository-topbar"><a class="brand-identity"[^>]*><img src="brand/mark-[0-9a-f]+\.svg"', home)
    assert re.search(r'class="identity-marks"><a class="identity-mark" href="https://www.omg.org/"', home)
    assert "project-section-features" in home
    assert "project-section-testimonials" in home
    assert "project-section-closing" in home
    # Five resource cards with their own icon, and the quotation mark on
    # each of the five testimonials.
    assert len(re.findall(r'<span[^>]*class="project-card-icon ', home)) == 10
    assert 'd="m22 7-8.5 8.5-5-5L2 17"' in home  # trending-up
    assert 'd="M9 18h6"' in home  # lightbulb
    styles = (site / "style.css").read_text(encoding="utf-8")
    assert "#ff6f00" in styles and "#303f9f" in styles
    assert (site / "brand/roboto.ttf").is_file()
    assert (site / "brand/NOTICE.txt").is_file()

    quadrants = (site / "quadrants/index.html").read_text(encoding="utf-8")
    assert 'class="ekgf-quadrants"' in quadrants
    for label in ("Method", "Capability Components", "Principles", "Maturity"):
        assert f'aria-label="{label}"' in quadrants

    contact = (site / "contact/index.html").read_text(encoding="utf-8")
    assert 'href="mailto:contact@ekgf.org"' in contact


if __name__ == "__main__":
    main()
