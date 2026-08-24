# ARS UK Ltd — website redesign

A responsive, static replacement for the current arsltd.co.uk WordPress site, built with
Bootstrap 5.3, hand-written CSS and vanilla JavaScript. No database, no plugins, no build
step required to deploy — upload the files and it runs.

---

## What is here

```
index.html          Home
about.html          About / company story / standards / careers
services.html       All ten services in detail + in-house facility
portfolio.html      Filterable project grid with lightbox
training.html       Training academy + enquiry form
contact.html        Survey request form, contact details, location
404.html            Not-found page
robots.txt          Crawl directives
sitemap.xml         XML sitemap
.nojekyll           Stops GitHub Pages running the files through Jekyll

assets/css/         styles.css — brand tokens and components layered over Bootstrap
assets/js/          main.js — theme, nav, reveals, counters, filter, lightbox, forms
assets/img/         Logo, background patterns and vector project imagery
assets/vendor/      Self-hosted Bootstrap, Bootstrap Icons and web fonts

tools/              Optional generator that assembles the pages (see below)
```

## Running it locally

It is plain static HTML, so any static server works:

```bash
python3 -m http.server 8000
# or
npx http-server -p 8000
```

Then open <http://localhost:8000>.

## Deploying

Upload the repository root to any web host, or enable GitHub Pages on this branch.
There is nothing to compile and no server-side runtime.

## Editing content

Each `.html` file is complete and readable — open it and edit the copy directly.

The header, footer and navigation are identical on every page, so a change to one of them
has to be made in all seven files. To avoid that, the `tools/` directory holds the small
generator used to build the site:

```bash
python3 tools/gen_img.py        # regenerate the vector imagery
python3 tools/gen_services.py   # rebuild the services page body from its data
python3 tools/gen_portfolio.py  # rebuild the projects page body from its data
python3 tools/build.py          # wrap every page body in the shared shell
```

`tools/build.py` holds the shared `<head>`, top bar, navigation and footer, plus the
per-page titles and meta descriptions. `tools/pages/*.html` holds each page's `<main>`.
Use either workflow — but if you start editing the root `.html` files by hand, stop
running `tools/build.py`, because it overwrites them.

## Content that still needs the client

These are marked with `PLACEHOLDER` comments in the HTML:

- **Photography** — every image is a vector placeholder. Real project photography drops
  straight into `assets/img/` at the same 4:3 ratio.
- **Testimonials** (home page) — three illustrative quotes to be replaced with approved
  client wording and attribution.
- **Project case studies** (projects page) — twelve representative entries; swap in real
  projects, clients and locations.
- **Accreditations** (home and about) — the tiles describe capabilities rather than naming
  schemes. Add the real logos and membership numbers (SafeContractor, CHAS,
  Constructionline, ISO, etc.) once confirmed.
- **Course details** (training page) — titles, awarding body, duration and pricing.
- **Office hours** (contact page) — confirm the published times.

## Wiring up the forms

Both forms validate in the browser and then show a confirmation without submitting,
because no backend is configured. To make them live:

1. Set the `action` attribute to your handler (a PHP mailer, Formspree, Netlify Forms,
   or a CRM endpoint).
2. Remove `data-demo="true"` from the `<form>` tag.

The fields are already named sensibly (`name`, `company`, `email`, `phone`, `service`,
`postcode`, `urgency`, `access`, `message`, `consent`).

## Notes on the build

- **Self-hosted everything.** Bootstrap, Bootstrap Icons and the Inter/Manrope web fonts
  are served from this domain. No CDN to go down and no visitor data sent to a third party.
- **Accessibility.** Verified with axe-core across all seven pages in both light and dark
  themes: zero violations against WCAG 2.1 A/AA plus best-practice rules. Skip link,
  visible focus states, keyboard-operable project cards, labelled form fields,
  `prefers-reduced-motion` respected.
- **Valid HTML.** All pages pass `html-validate` on its recommended ruleset.
- **Responsive.** Checked at 390, 768, 1024 and 1440 px with no horizontal overflow.
- **Dark mode.** Follows the operating system by default; the toggle in the header
  overrides it and the choice is remembered.
- **SEO.** Per-page titles, meta descriptions, canonical URLs, Open Graph tags,
  `LocalBusiness` structured data on the home page, sitemap and robots file.
- **Performance.** All imagery is SVG, every `<img>` carries width/height to prevent
  layout shift, below-the-fold images are lazy-loaded, and scripts are deferred.
