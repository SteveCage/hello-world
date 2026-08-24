#!/usr/bin/env python3
"""Generate the projects page: filterable grid + one shared lightbox modal."""
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pages", "portfolio.html")

CATS = [("all", "All projects"), ("spraying", "On-site spraying"), ("cladding", "Cladding &amp; panels"),
        ("shopfronts", "Shopfronts &amp; retail"), ("glass", "Glass repair"),
        ("coatings", "Protective coatings"), ("interiors", "Interiors &amp; ceilings")]

P = [
 dict(img="project-01.svg", cat="spraying", cat_label="On-site spraying",
      title="Curtain wall colour change", meta="Grade A office tower, City of London",
      alt="Curtain wall colour change to a City of London office tower",
      desc="A full-height glazed elevation taken from its original dark bronze to the incoming "
           "owner's corporate grey, sprayed in place from mast climbers over a phased programme "
           "with the building fully occupied throughout.",
      scope="Survey and colour match; trial bay sign-off; masking and containment; on-site "
            "application to mullions, transoms and pressings; photographic QA record."),
 dict(img="project-02.svg", cat="cladding", cat_label="Cladding &amp; panels",
      title="Distribution centre cladding recoating", meta="Logistics hub, East Midlands",
      alt="Distribution centre profiled cladding and shutter doors recoated",
      desc="Twenty-year-old profiled sheet cladding, gutters and shutter doors recoated on site "
           "to reinstate weather protection and corporate colour, phased around a 24-hour "
           "distribution operation.",
      scope="Clean down and degrease; corrosion treatment; cut-edge detailing; full recoat to "
            "cladding, shutters and rainwater goods; works around live deliveries."),
 dict(img="project-03.svg", cat="shopfronts", cat_label="Shopfronts &amp; retail",
      title="Flagship shopfront rebrand", meta="National retail estate, overnight roll-out",
      alt="Flagship retail shopfront resprayed to a new brand colour",
      desc="A rebrand delivered store by store overnight so that every unit opened for trade the "
           "following morning in the new corporate colour, with consistency held across the "
           "whole estate.",
      scope="Repair and make-good; fascia, frame, column and entrance door respray; glass repair "
            "where required; restorative clean; store handed back before opening."),
 dict(img="project-04.svg", cat="cladding", cat_label="Cladding &amp; panels",
      title="Rainscreen panel repair", meta="Residential development, Greater London",
      alt="Rainscreen cassette panel repairs to a residential development",
      desc="Impact and installation damage across multiple rainscreen cassettes repaired and "
           "refinished in situ, avoiding the lead time and craneage a panel replacement would "
           "have required close to handover.",
      scope="Damage survey and panel schedule; on-site repair and refinishing; blended colour "
            "match into adjacent cassettes; QA sign-off ahead of practical completion."),
 dict(img="project-05.svg", cat="interiors", cat_label="Interiors &amp; ceilings",
      title="Atrium ceiling restoration", meta="Healthcare premises, South East",
      alt="Suspended ceiling grid and tiles restored in a healthcare atrium",
      desc="Water-stained and discoloured suspended ceiling tiles and grid cleaned and recoated "
           "in place, keeping the services above the ceiling undisturbed and the department in "
           "use.",
      scope="Tile and grid clean; stain treatment; recoat in place; localised repair; "
            "out-of-hours working around clinical activity."),
 dict(img="project-06.svg", cat="glass", cat_label="Glass repair",
      title="Concourse glazing restoration", meta="Live transport hub",
      alt="Glass scratch removal across a station concourse glazing",
      desc="Scratch and scuff damage removed from concourse and retail glazing during engineering "
           "hours, restoring optical clarity without replacing a single pane or erecting a "
           "hoarding.",
      scope="Depth assessment of every pane; on-site scratch removal and polishing; distortion "
            "checks; night working within possession windows."),
 dict(img="project-07.svg", cat="coatings", cat_label="Protective coatings",
      title="Intumescent coating to exposed steel", meta="Commercial fit-out, London",
      alt="Intumescent fire protection coating applied to exposed structural steel",
      desc="Exposed structural steel given its specified period of fire resistance, finished with "
           "a decorative top coat to the architect's colour and handed over with a full "
           "thickness record.",
      scope="Substrate preparation and priming; intumescent application to specification; dry "
            "film thickness readings; decorative top coat; documentation pack."),
 dict(img="project-08.svg", cat="spraying", cat_label="On-site spraying",
      title="Restorative clean and recoat", meta="Listed facade, city centre",
      alt="Restorative clean and recoat to a listed stone and metal facade",
      desc="Pollution staining and run-off removed from a sensitive facade, with the metalwork "
           "repaired and recoated to a matched finish under a method agreed with the "
           "conservation officer.",
      scope="Trial panels and approval; restorative cleaning; metalwork repair; colour matched "
            "recoating; protective treatment."),
 dict(img="project-09.svg", cat="spraying", cat_label="On-site spraying",
      title="Anodised framing repair", meta="Airport terminal, UK",
      alt="Anodised aluminium framing repaired in an airport terminal",
      desc="Damaged anodised framing blended back into the surrounding elevation across a live "
           "terminal, working landside and airside within strict permit and escort conditions.",
      scope="Anodised repair and colour blending; airside permits and escorts; night working; "
            "phased zone-by-zone handback."),
 dict(img="project-10.svg", cat="spraying", cat_label="On-site spraying",
      title="Dilapidations spray package", meta="Let office floor, Thames Valley",
      alt="Dilapidations spray package to a let office floor",
      desc="End-of-lease make-good delivered as a single package so the floor could be re-let "
           "immediately, covering everything the incoming schedule of dilapidations picked up.",
      scope="Dilapidations survey; metalwork and frame respray; ceiling restoration; glass "
            "repair; final clean and handover."),
 dict(img="project-11.svg", cat="cladding", cat_label="Cladding &amp; panels",
      title="Composite panel repairs", meta="Food production facility",
      alt="Composite panel repairs in a food production facility",
      desc="Fork truck impact damage to hygienic composite wall panels repaired and resealed to a "
           "cleanable finish during planned wash-down windows, avoiding a panel replacement "
           "shutdown.",
      scope="Damage schedule; contained clean working; panel face repair; sealing and coving "
            "reinstatement; colour matched cleanable finish."),
 dict(img="project-12.svg", cat="glass", cat_label="Glass repair",
      title="Balustrade and roof light repairs", meta="Leisure development, Midlands",
      alt="Balustrade and roof light glass repairs at a leisure development",
      desc="Construction-phase damage to balustrade glass and roof lights repaired at height, "
           "clearing a defect list that would otherwise have delayed handover by weeks.",
      scope="Access planning and rope access; scratch and deposit removal; cement and grinding "
            "damage treatment; defect list sign-off."),
]

HEADER = """<main id="main">

<section class="hero hero--page">
  <div class="container">
    <nav aria-label="Breadcrumb">
      <ol class="breadcrumb">
        <li class="breadcrumb-item"><a href="index.html">Home</a></li>
        <li class="breadcrumb-item active" aria-current="page">Projects</li>
      </ol>
    </nav>
    <div class="row align-items-end g-4">
      <div class="col-lg-7">
        <span class="eyebrow eyebrow--light">Selected work</span>
        <h1 class="mb-3">Projects delivered across the UK and Ireland</h1>
        <p class="lead mb-0">
          Offices, retail estates, transport hubs, healthcare, logistics and industrial premises &mdash;
          repaired in place, in use, and usually outside normal hours.
        </p>
      </div>
      <div class="col-lg-5">
        <div class="d-flex flex-wrap gap-2 justify-content-lg-end">
          <a class="btn btn-accent" href="contact.html">Discuss your project</a>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <!-- PLACEHOLDER CONTENT: the twelve entries below are representative of the work ARS
         delivers. Replace the imagery, titles and client detail with approved case studies
         and photography before go-live. -->
    <div class="d-flex flex-column align-items-center gap-3 mb-5 reveal">
      <h2 class="visually-hidden">Filter projects by type</h2>
      <div class="filter-bar" data-filter-bar role="group" aria-label="Filter projects by type">
%FILTERS%
      </div>
      <p class="small text-muted-2 mb-0" data-filter-count aria-live="polite">12 projects</p>
    </div>

    <div class="project-grid">
%CARDS%
    </div>
  </div>
</section>

<!-- Sector strip -->
<section class="section section--ink">
  <div class="container">
    <div class="row g-4 g-lg-5 align-items-center">
      <div class="col-lg-5 reveal">
        <span class="eyebrow eyebrow--light">Sectors</span>
        <h2 class="mb-3">Where we work</h2>
        <p class="lead mb-0">
          If a building has a coated, glazed or hard surface that has taken damage, the same
          disciplines apply. Only the access, the permits and the working hours change.
        </p>
      </div>
      <div class="col-lg-7 reveal" data-reveal-delay="80">
        <div class="row g-3">
%SECTORS%
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="cta-band reveal">
      <div class="row align-items-center g-4">
        <div class="col-lg-8">
          <h2 class="mb-2">Want references for work like yours?</h2>
          <p class="mb-0">We can put you in touch with clients on comparable buildings, sectors
             and access arrangements.</p>
        </div>
        <div class="col-lg-4 text-lg-end">
          <a class="btn btn-accent btn-lg w-100 mb-2" href="contact.html">Ask for references</a>
          <a class="btn btn-outline-light-2 w-100" href="{{TEL_HREF}}">
            <i class="bi bi-telephone me-2"></i>{{TEL}}
          </a>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- Shared lightbox -->
<div class="modal fade" id="projectModal" tabindex="-1" aria-labelledby="projectModalLabel">
  <div class="modal-dialog modal-lg modal-dialog-centered modal-dialog-scrollable">
    <div class="modal-content">
      <div class="modal-header border-0 pb-0">
        <div>
          <span class="chip" data-modal-cat></span>
          <h2 class="h4 mt-2 mb-0" id="projectModalLabel" data-modal-title>Project details</h2>
        </div>
        <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
      </div>
      <div class="modal-body">
        <img data-modal-img class="mb-3" alt=""
             src="data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7">
        <p data-modal-desc></p>
        <h3 class="h6 text-uppercase fw-bold mt-4 mb-2" style="letter-spacing:.1em">Scope of works</h3>
        <p class="text-muted-2 mb-0" data-modal-scope></p>
      </div>
      <div class="modal-footer border-0">
        <a class="btn btn-brand" href="contact.html">Discuss a similar project</a>
      </div>
    </div>
  </div>
</div>

</main>
"""

SECTORS = [("bi-building", "Commercial offices"), ("bi-shop", "Retail &amp; leisure"),
           ("bi-train-front", "Transport &amp; infrastructure"), ("bi-hospital", "Healthcare"),
           ("bi-mortarboard", "Education"), ("bi-box-seam", "Logistics &amp; industrial"),
           ("bi-houses", "Residential developments"), ("bi-bank", "Public &amp; heritage")]


def card(p):
    return f"""      <article class="project-card reveal" data-category="{p['cat']}">
        <img src="assets/img/{p['img']}" width="800" height="600" alt="{p['alt']}" loading="lazy">
        <div class="project-card__body">
          <span class="project-card__cat">{p['cat_label']}</span>
          <h3 class="project-card__title">{p['title']}</h3>
          <p class="project-card__meta mb-0">{p['meta']}</p>
        </div>
        <button type="button" class="project-card__btn" data-project-open
                data-title="{p['title']}" data-cat-label="{p['cat_label']}"
                data-desc="{p['desc']}" data-scope="{p['scope']}">
          <span class="visually-hidden">View project details: {p['title']}</span>
        </button>
      </article>
"""


filters = "\n".join(
    f'        <button type="button" class="filter-btn{" is-active" if c == "all" else ""}" '
    f'data-filter="{c}" aria-pressed="{"true" if c == "all" else "false"}">{label}</button>'
    for c, label in CATS)
cards = "".join(card(p) for p in P)
sectors = "\n".join(
    f'          <div class="col-6 col-md-3"><div class="stat-card h-100">'
    f'<i class="bi {icon} fs-3 d-block mb-2" style="color:var(--ars-blue)"></i>'
    f'<div class="stat-card__label mt-0">{name}</div></div></div>'
    for icon, name in SECTORS)

html = (HEADER.replace("%FILTERS%", filters)
              .replace("%CARDS%", cards)
              .replace("%SECTORS%", sectors))
with open(OUT, "w") as f:
    f.write(html)
print("portfolio body written:", len(html), "bytes")
