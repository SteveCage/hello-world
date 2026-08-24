#!/usr/bin/env python3
"""Assemble the static site from one shared shell + per-page bodies.

Output is plain, complete HTML — no runtime templating, nothing to install.
Editing the header or footer here keeps every page identical.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)          # repository root — where the .html files land
PAGES = os.path.join(HERE, "pages")   # per-page <main> bodies
SITE = "https://www.arsltd.co.uk"

TEL_HREF = "tel:+441268511423"
TEL = "+44 (0)1268 511423"
EMAIL = "solutions@arsltd.co.uk"

SERVICES = [
    ("on-site-spraying",    "On-Site Spray Repairs & Recoating", "Curtain walling, cladding and metalwork resprayed in place"),
    ("curtain-wall",        "Curtain Wall & Rainscreen Repairs", "Panel damage, re-fabrication, colour change and dilapidations"),
    ("glass-repair",        "Glass Damage Repair & Scratch Removal", "Scratches, scuffs, weld splatter and mineral deposits removed"),
    ("industrial-cladding", "Industrial Cladding, Doors & Roofs", "Profiled sheet, shutters and roof coatings recoated on site"),
    ("shopfronts",          "Shopfront Recoating & Rebranding", "Roll-out brand colour changes across retail estates"),
    ("intumescent",         "Intumescent & Fire Retardant Coatings", "Certified fire protection applied to steel and substrates"),
    ("composite-panels",    "Composite Panel Repairs", "Impact damage repaired in food, pharma and clean environments"),
    ("anodised",            "Anodised & Architectural Steelwork", "Anodised finishes and architectural metalwork made good"),
    ("ceilings",            "Suspended Ceiling Restoration", "Tiles and grids restored without stripping the ceiling out"),
    ("restorative-cleaning","Restorative Cleaning & SMART Repairs", "Hard surface cleans, protection and small-area repairs"),
]

HEAD = """<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{site}/{slug}">
<meta name="theme-color" content="#0B1A2A">
<meta name="robots" content="index, follow">

<!-- Open Graph / social -->
<meta property="og:type" content="website">
<meta property="og:site_name" content="ARS UK Ltd">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{site}/{slug}">
<meta property="og:image" content="{site}/assets/img/hero-facade.svg">
<meta property="og:locale" content="en_GB">
<meta name="twitter:card" content="summary_large_image">

<link rel="icon" href="assets/img/logo-mark.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/img/logo-mark.svg">

<!-- Everything below is served from this domain: no CDN, no third-party request,
     nothing to break when someone else's edge node has a bad day. -->
<link rel="preload" href="assets/vendor/fonts/inter-400-567244.woff2" as="font" type="font/woff2" crossorigin>
<link href="assets/vendor/fonts.css" rel="stylesheet">
<link href="assets/vendor/bootstrap/css/bootstrap.min.css" rel="stylesheet">
<link href="assets/vendor/bootstrap-icons/font/bootstrap-icons.min.css" rel="stylesheet">
<link href="assets/css/styles.css" rel="stylesheet">
{extra_head}</head>
<body>
<a class="skip-link" href="#main">Skip to main content</a>
"""

TOPBAR = """
<header class="site-header">
  <div class="topbar d-none d-md-block">
    <div class="container d-flex flex-wrap align-items-center justify-content-between gap-2 py-2">
      <div class="d-flex align-items-center gap-3">
        <span class="badge-24">24/7 CALL-OUT</span>
        <span><i class="bi bi-geo-alt me-1"></i>Canvey Island, Essex &mdash; working UK-wide, Ireland &amp; overseas</span>
      </div>
      <div class="d-flex align-items-center gap-3">
        <a href="{tel_href}"><i class="bi bi-telephone-fill me-1"></i>{tel}</a>
        <a href="mailto:{email}"><i class="bi bi-envelope-fill me-1"></i>{email}</a>
      </div>
    </div>
  </div>
"""

NAV = """
  <nav class="navbar navbar-expand-lg py-0" aria-label="Main navigation">
    <div class="container">
      <a class="brand" href="index.html" aria-label="ARS UK Ltd — home">
        <img src="assets/img/logo-mark.svg" alt="" class="brand__mark" width="44" height="44">
        <span>
          <span class="brand__name">ARS<span class="brand__accent">UK</span></span>
          <span class="brand__tag">Spray &amp; Surface Repair</span>
        </span>
      </a>

      <div class="d-flex align-items-center gap-2 order-lg-3">
        <button class="theme-toggle" type="button" data-theme-toggle aria-pressed="false" title="Switch theme">
          <i class="bi bi-moon-stars-fill" aria-hidden="true"></i>
          <span class="visually-hidden">Toggle light and dark theme</span>
        </button>
        <a class="btn btn-accent btn-sm d-none d-sm-inline-flex" href="contact.html">Request a survey</a>
        <button class="navbar-toggler d-lg-none" type="button" data-bs-toggle="collapse"
                data-bs-target="#mainNav" aria-controls="mainNav" aria-expanded="false"
                aria-label="Toggle navigation">
          <i class="bi bi-list fs-4" aria-hidden="true"></i>
        </button>
      </div>

      <div class="collapse navbar-collapse order-lg-2" id="mainNav">
        <ul class="navbar-nav mx-lg-auto mb-0">
          <li class="nav-item"><a class="nav-link{a_home}" href="index.html"{c_home}>Home</a></li>
          <li class="nav-item"><a class="nav-link{a_about}" href="about.html"{c_about}>About</a></li>
          <li class="nav-item dropdown">
            <a class="nav-link dropdown-toggle{a_services}" href="services.html"
               data-bs-toggle="dropdown" aria-expanded="false"{c_services}>Services</a>
            <ul class="dropdown-menu">
{service_items}
              <li><hr class="dropdown-divider"></li>
              <li><a class="dropdown-item fw-bold" href="services.html">All services &amp; capabilities</a></li>
            </ul>
          </li>
          <li class="nav-item"><a class="nav-link{a_portfolio}" href="portfolio.html"{c_portfolio}>Projects</a></li>
          <li class="nav-item"><a class="nav-link{a_training}" href="training.html"{c_training}>Training</a></li>
          <li class="nav-item"><a class="nav-link{a_contact}" href="contact.html"{c_contact}>Contact</a></li>
        </ul>
      </div>
    </div>
  </nav>
</header>
"""

FOOTER = """
<footer class="site-footer">
  <div class="container">
    <div class="row g-4">
      <div class="col-lg-4">
        <a class="brand mb-3" href="index.html">
          <img src="assets/img/logo-mark.svg" alt="" class="brand__mark" width="44" height="44">
          <span>
            <span class="brand__name">ARS<span class="brand__accent">UK</span></span>
            <span class="brand__tag">Spray &amp; Surface Repair</span>
          </span>
        </a>
        <p class="mb-3">On-site spray coating, glass and hard surface repair to the
          construction, commercial and retail sectors. Family run since 1992.</p>
        <div class="d-flex gap-2">
          <a class="social-link" href="https://www.linkedin.com/company/ars-uk-ltd" aria-label="ARS UK Ltd on LinkedIn" rel="noopener"><i class="bi bi-linkedin"></i></a>
          <a class="social-link" href="https://www.facebook.com/ArsLtdEssex/" aria-label="ARS UK Ltd on Facebook" rel="noopener"><i class="bi bi-facebook"></i></a>
          <a class="social-link" href="{tel_href}" aria-label="Call ARS UK Ltd"><i class="bi bi-telephone-fill"></i></a>
        </div>
      </div>

      <div class="col-6 col-lg-3">
        <h2 class="footer-title">Services</h2>
        <ul class="footer-list">
{footer_services}
        </ul>
      </div>

      <div class="col-6 col-lg-2">
        <h2 class="footer-title">Company</h2>
        <ul class="footer-list">
          <li><a href="about.html">About us</a></li>
          <li><a href="portfolio.html">Projects</a></li>
          <li><a href="training.html">Training</a></li>
          <li><a href="services.html#facility">In-house facility</a></li>
          <li><a href="contact.html">Contact</a></li>
        </ul>
      </div>

      <div class="col-lg-3">
        <h2 class="footer-title">Get in touch</h2>
        <ul class="footer-list">
          <li><a href="{tel_href}"><i class="bi bi-telephone-fill me-2"></i>{tel}</a></li>
          <li><a href="mailto:{email}"><i class="bi bi-envelope-fill me-2"></i>{email}</a></li>
          <li class="mt-2 d-flex gap-2">
            <i class="bi bi-geo-alt-fill mt-1"></i>
            <address class="mb-0">
              Application House,<br>
              Prout Industrial Estate,<br>
              Point Road, Canvey Island,<br>
              Essex SS8 7TJ
            </address>
          </li>
        </ul>
      </div>
    </div>

    <div class="footer-bottom d-flex flex-wrap justify-content-between gap-2">
      <p class="mb-0">&copy; <span data-year>2026</span> ARS UK Ltd. All rights reserved.</p>
      <p class="mb-0">Registered in England &amp; Wales. 24/7 nationwide &amp; overseas service.</p>
    </div>
  </div>
</footer>

<nav class="call-bar" aria-label="Quick contact">
  <a href="{tel_href}"><i class="bi bi-telephone-fill"></i>Call us</a>
  <a href="mailto:{email}"><i class="bi bi-envelope-fill"></i>Email</a>
  <a href="contact.html"><i class="bi bi-clipboard-check-fill"></i>Free survey</a>
</nav>

<button class="to-top" type="button" aria-label="Back to top"><i class="bi bi-arrow-up"></i></button>

<script src="assets/vendor/bootstrap/js/bootstrap.bundle.min.js" defer></script>
<script src="assets/js/main.js" defer></script>
</body>
</html>
"""

JSONLD = """<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "HomeAndConstructionBusiness",
  "name": "ARS UK Ltd",
  "alternateName": "ARS Ltd",
  "description": "On-site spray coating, glass repair and hard surface repair specialists serving the construction, commercial and retail sectors. Established 1992.",
  "url": "https://www.arsltd.co.uk/",
  "telephone": "+441268511423",
  "email": "solutions@arsltd.co.uk",
  "foundingDate": "1992",
  "logo": "https://www.arsltd.co.uk/assets/img/logo-mark.svg",
  "image": "https://www.arsltd.co.uk/assets/img/hero-facade.svg",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "Application House, Prout Industrial Estate, Point Road",
    "addressLocality": "Canvey Island",
    "addressRegion": "Essex",
    "postalCode": "SS8 7TJ",
    "addressCountry": "GB"
  },
  "areaServed": [
    { "@type": "Country", "name": "United Kingdom" },
    { "@type": "Country", "name": "Ireland" }
  ],
  "openingHoursSpecification": [{
    "@type": "OpeningHoursSpecification",
    "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],
    "opens": "00:00",
    "closes": "23:59",
    "description": "24/7 call-out for reactive repairs"
  }],
  "sameAs": [
    "https://uk.linkedin.com/company/ars-uk-ltd",
    "https://www.facebook.com/ArsLtdEssex/"
  ]
}
</script>
"""


AMP = re.compile(r'&(?!(?:[a-zA-Z][a-zA-Z0-9]*|#\d+|#[xX][0-9a-fA-F]+);)')


def esc(text):
    """Encode bare ampersands without double-escaping existing entities."""
    return AMP.sub('&amp;', text)


def nav_for(active):
    keys = ["home", "about", "services", "portfolio", "training", "contact"]
    fmt = {}
    for k in keys:
        on = (k == active)
        fmt["a_" + k] = " active" if on else ""
        fmt["c_" + k] = ' aria-current="page"' if on else ""
    items = []
    for slug, name, blurb in SERVICES:
        items.append(f'              <li><a class="dropdown-item" href="services.html#{slug}">{esc(name)}'
                     f'<small>{esc(blurb)}</small></a></li>')
    fmt["service_items"] = "\n".join(items)
    return NAV.format(**fmt)


def footer_html():
    links = "\n".join(
        f'          <li><a href="services.html#{slug}">{esc(name)}</a></li>'
        for slug, name, _ in SERVICES[:6])
    return FOOTER.format(footer_services=links, tel_href=TEL_HREF, tel=TEL, email=EMAIL)


META = {
    "index.html": dict(
        active="home",
        title="ARS UK Ltd | On-Site Spray Repair, Cladding Recoating & Glass Repair",
        description="Specialist on-site spraying, curtain wall and cladding repair, glass scratch removal and fire retardant coatings. Family run since 1992, 24/7 UK-wide, Ireland and overseas.",
        slug=""),
    "about.html": dict(
        active="about",
        title="About ARS UK Ltd | Spray & Surface Repair Specialists Since 1992",
        description="Family run since 1992, ARS UK Ltd delivers on-site spray and hard surface repair from a Canvey Island facility with an 8m spray booth, testing lab and in-house training academy.",
        slug="about.html"),
    "services.html": dict(
        active="services",
        title="Services | On-Site Spraying, Cladding, Glass & Intumescent Coatings",
        description="Ten specialist services: on-site spray repairs, curtain wall and rainscreen repair, glass scratch removal, industrial cladding recoating, shopfront rebranding, intumescent coatings and more.",
        slug="services.html"),
    "portfolio.html": dict(
        active="portfolio",
        title="Projects | Cladding Recoating, Shopfront Spraying & Glass Repair",
        description="Selected on-site spray repair, cladding recoating, shopfront rebranding and glass restoration projects delivered across the UK and Ireland by ARS UK Ltd.",
        slug="portfolio.html"),
    "training.html": dict(
        active="training",
        title="Training | Approved Spray, Coating & Glass Repair Courses",
        description="ARS UK Ltd is an approved training provider with a dedicated practical training room for spray application, coating inspection and glass repair techniques.",
        slug="training.html"),
    "contact.html": dict(
        active="contact",
        title="Contact ARS UK Ltd | Free Site Survey & 24/7 Call-Out",
        description="Talk to ARS UK Ltd about on-site spray and surface repair. Call +44 (0)1268 511423, email solutions@arsltd.co.uk or request a free site survey.",
        slug="contact.html"),
    "404.html": dict(
        active="",
        title="Page not found | ARS UK Ltd",
        description="The page you were looking for has moved. Browse ARS UK Ltd services, projects and contact details.",
        slug="404.html",
        extra_head='<meta name="robots" content="noindex, follow">\n'),
}


def build():
    built = []
    for filename, meta in META.items():
        body_path = os.path.join(PAGES, filename)
        if not os.path.exists(body_path):
            print("  ! missing body:", filename, file=sys.stderr)
            continue
        with open(body_path) as f:
            body = f.read()

        extra_head = meta.get("extra_head", "")
        if filename == "index.html":
            extra_head += JSONLD

        html = HEAD.format(title=esc(meta["title"]), description=esc(meta["description"]),
                           site=SITE, slug=meta["slug"], extra_head=extra_head)
        html += TOPBAR.format(tel_href=TEL_HREF, tel=TEL, email=EMAIL)
        html += nav_for(meta["active"])
        html += body
        html += footer_html()

        html = (html.replace("{{TEL_HREF}}", TEL_HREF)
                    .replace("{{TEL}}", TEL)
                    .replace("{{EMAIL}}", EMAIL))

        with open(os.path.join(ROOT, filename), "w") as f:
            f.write(html)
        built.append(filename)
    print("built:", ", ".join(built))


if __name__ == "__main__":
    build()
