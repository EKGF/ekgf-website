"""Check the routes and core content in a built GraphArch apex preview."""

from pathlib import Path
import re
import sys


def main():
    site = Path(sys.argv[1])
    for route in (
        "",
        "about",
        "contact",
        "membership",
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
    # Published at https://ekgf.org/: canonical links, a sitemap and the icon.
    assert '<link rel="canonical" href="https://ekgf.org/">' in home
    assert re.search(r'<link rel="icon" href="assets/image-[0-9a-f]+\.png">', home)
    sitemap = (site / "sitemap.xml").read_text(encoding="utf-8")
    for route in ("", "about/", "quadrants/", "resources/", "membership/", "contact/", "team/"):
        assert f"<loc>https://ekgf.org/{route}</loc>" in sitemap, route
    styles = (site / "style.css").read_text(encoding="utf-8")
    assert "#ff6f00" in styles and "#303f9f" in styles
    assert (site / "brand/roboto.ttf").is_file()
    assert (site / "brand/NOTICE.txt").is_file()

    quadrants = (site / "quadrants/index.html").read_text(encoding="utf-8")
    # The diagram renders once per viewport (wide and narrow).
    assert len(re.findall(r'class="ekgf-quadrants ga-viewport-(?:wide|narrow)"', quadrants)) == 2
    for label in ("Method", "Capability Components", "Principles", "Maturity"):
        assert f'aria-label="{label}"' in quadrants

    contact = (site / "contact/index.html").read_text(encoding="utf-8")
    assert 'href="mailto:contact@ekgf.org"' in contact
    assert "<form" not in contact
    assert "project-section-lead" in contact and "project-section-aside" in contact

    # The work products live on their own sites; their old routes redirect.
    for route, url in (
        ("method", "https://method.ekgf.org/"),
        ("catalog", "https://catalog.ekgf.org/use-case/client-360/"),
        ("maturity", "https://maturity.ekgf.org/"),
        ("principles", "https://principles.ekgf.org/principle/#10-principles"),
    ):
        html = (site / route / "index.html").read_text(encoding="utf-8")
        assert f'<link rel="canonical" href="{url}">' in html, route
        assert f'content="1;url={url}"' in html, route

    # Interior pages: the full-width marketing frame, production's header
    # controls and title format, and the ekgf.org footer.
    titles = {
        "about": "About", "resources": "Resources", "membership": "Membership",
        "contact": "Contact", "team": "Team",
    }
    for route, title in titles.items():
        html = (site / route / "index.html").read_text(encoding="utf-8")
        assert 'data-page-frame="marketing"' in html, route
        assert f"<title>{title} | EKGF</title>" in html, route
        assert "data-sidebar-hidden" in html, route
        assert 'class="breadcrumbs"' not in html, route
        assert "page-neighbors" not in html, route
        assert "color-scheme-toggle" in html, route
        assert "navigation-menu-toggle" in html, route
        assert "site-pdf" not in html, route
        # GraphArch credits itself once, as the last footer line.
        assert html.count('class="site-footer-credit"') == 1, route
        assert html.index("Copyright © 2026 EDMCouncil Inc.") < html.index("site-footer-credit"), route
        assert "CC BY-SA 4.0" in html, route
        assert "Copyright © 2026 EDMCouncil Inc." in html, route
        assert "ekgf.github.io/grapharch/\">GraphArch</a></li>" not in html, route
    about = (site / "about/index.html").read_text(encoding="utf-8")
    assert about.count('class="project-card-icon ') == 4
    assert 'href="https://method.ekgf.org/"' in about
    assert "project-surface-muted" in about
    resources = (site / "resources/index.html").read_text(encoding="utf-8")
    assert resources.count('class="project-card-icon ') == 6
    assert "project-surface-accent" in resources
    membership = (site / "membership/index.html").read_text(encoding="utf-8")
    assert membership.count('class="project-card-icon ') == 7
    assert "project-card-block" in membership
    team = (site / "team/index.html").read_text(encoding="utf-8")
    assert team.count('class="project-card-icon ') == 4
    assert 'href="https://ekgf.org/team/"' in about or 'href="../team/"' in about


if __name__ == "__main__":
    main()
