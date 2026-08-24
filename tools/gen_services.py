#!/usr/bin/env python3
"""Generate the services page body from structured data so all ten blocks stay consistent."""
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pages", "services.html")

S = [
 dict(slug="on-site-spraying", title="On-Site Spray Repairs &amp; Recoating",
      img="svc-onsite-spraying.svg",
      alt="Operative spray-repairing a glazed elevation on site",
      lead="Our core discipline: bringing an existing coated surface back to a specified finish "
           "without removing it from the building.",
      body=["We have developed techniques that enable successful repair and recoating to the "
            "great majority of finishes on the market &mdash; polyester powder coat, PVF2, "
            "anodised, wet spray and specialist architectural systems. Works are carried out "
            "in situ under full masking and containment, from whatever access the elevation "
            "demands.",
            "Because the team is directly employed and trained in house, the operative preparing "
            "the substrate is the same one applying the finish and signing it off."],
      bullets=["On-site damage repair to individual panels, frames and feature metalwork",
               "Whole-elevation recoating and colour change",
               "Re-fabrication and refurbishment of existing units",
               "Dilapidations packages for lease end and re-letting",
               "Off-site spraying of removed units in our own booth"],
      specs=[("Finishes", "PPC, PVF2, anodised, wet spray, specialist architectural coatings"),
             ("Substrates", "Aluminium, steel, galvanised, stainless, composite, timber, GRP"),
             ("Access", "Scaffold, mast climber, MEWP, cradle, rope access"),
             ("Typical sectors", "Construction, commercial, retail, transport, education")]),

 dict(slug="curtain-wall", title="Curtain Wall &amp; Rainscreen Panel Repairs",
      img="svc-curtain-wall.svg",
      alt="Curtain walling and rainscreen panel elevation under repair",
      lead="Specialist high quality on-site and off-site spraying to all manner of curtain wall "
           "and cladding elements.",
      body=["Curtain walling takes damage at every stage of a building&rsquo;s life &mdash; during "
            "installation, from following trades, from impact, from weathering and from the "
            "stripping out of tenant fit-outs. Replacing a bay is slow and expensive; matching "
            "a repair into the surrounding elevation is what we do every week.",
            "PPC and anodised curtain walling repair and re-coating is handled as a single "
            "package: survey, colour match, sample sign-off, application and QA record."],
      bullets=["Impact and installation damage to mullions, transoms and pressings",
               "Rainscreen and cassette panel repair and refinishing",
               "Colour change across a full elevation or a single feature bay",
               "Post-fit-out and dilapidations make-good",
               "Corrosion treatment and protective recoating"],
      specs=[("Systems", "Stick, unitised, cassette rainscreen, pressed panel, capped and structural glazing"),
             ("Works", "Repair, re-fabrication, refurbishment, colour change, dilapidations"),
             ("Control", "Trial area sign-off before main works, photographic QA record"),
             ("Programme", "Day, night and weekend working to suit occupation")]),

 dict(slug="glass-repair", title="Glass Damage Repair &amp; Scratch Removal",
      img="svc-glass.svg",
      alt="Scratch damage being polished out of a glazed shopfront",
      lead="Damaged glass repaired in place for the construction, commercial and retail sectors "
           "&mdash; shopfronts, curtain walling, roof lights, balustrades and partitions.",
      body=["Glass replacement means lead time, craneage, road closures and, in a live building, "
            "a hoarding where a shopfront should be. Our glass scratch removal system takes the "
            "damage out of the pane on site, restoring optical clarity without distortion.",
            "We assess every pane before quoting. Where damage is too deep to remove within safe "
            "limits, we say so &mdash; and help you specify the replacement instead."],
      bullets=["Light scuffs, scratches and scrape damage",
               "Chips, shells and edge damage",
               "Concrete splash, grinding damage and weld splatter",
               "Mineral deposits, run-off staining and etching",
               "Graffiti and acid-etch vandalism removal"],
      specs=[("Applications", "Shopfronts, curtain walling, roof lights, balustrades, partitions, screens"),
             ("Assessment", "On-site depth assessment before works are quoted"),
             ("Benefit", "No replacement lead time, no craneage, no hoarding"),
             ("Sectors", "Retail, transport, commercial offices, leisure, education")]),

 dict(slug="industrial-cladding", title="Industrial Cladding Recoating, Doors &amp; Roofs",
      img="svc-industrial-cladding.svg",
      alt="Profiled industrial cladding and roller shutter doors being recoated",
      lead="Tired industrial envelopes brought back to a serviceable, presentable finish without "
           "a re-clad.",
      body=["Profiled sheet cladding, roller shutters, personnel doors and roof sheets all reach a "
            "point where the original coating has chalked, faded or begun to break down. Recoating "
            "on site reinstates weather protection and appearance for a fraction of the cost, "
            "disruption and waste of replacement.",
            "Works are phased around production, deliveries and shift patterns &mdash; distribution "
            "and manufacturing sites rarely have the luxury of shutting down."],
      bullets=["Profiled and flat sheet cladding recoating",
               "Roller shutter, sectional and personnel door refinishing",
               "Roof sheet coating and weather protection",
               "Corrosion treatment, cut-edge and fixing detail work",
               "Corporate colour change across an industrial estate"],
      specs=[("Assets", "Cladding, roofs, shutters, doors, gutters, rainwater goods, steelwork"),
             ("Preparation", "Clean down, degrease, abrade, corrosion treatment, priming"),
             ("Working hours", "Around shifts, deliveries and production &mdash; including nights"),
             ("Outcome", "Extended asset life and reinstated weather protection")]),

 dict(slug="shopfronts", title="Shopfront Recoating &amp; Rebranding Refurbishments",
      img="svc-shopfront.svg",
      alt="Retail shopfront resprayed into a new brand colour",
      lead="Retail estates rebranded store by store, overnight, with consistent colour from the "
           "first unit to the last.",
      body=["A rebrand only works if every store looks the same. We repair and make good the "
            "existing shopfront, respray it to the new corporate colour and hand it back ready "
            "to trade the following morning &mdash; frames, fascias, columns, entrance doors and "
            "surrounding metalwork included.",
            "For single sites we deliver the same service as a straight refurbishment: repair, "
            "decorate and make the frontage weather and pollution resistant again."],
      bullets=["Overnight and out-of-hours working, store open next day",
               "Estate-wide colour consistency and control",
               "Fascia, frame, column, canopy and entrance door refinishing",
               "Repairs and make-good before coating",
               "Roll-out programmes managed across multiple regions"],
      specs=[("Delivery", "Single site or national roll-out programme"),
             ("Hours", "Overnight, early morning and out of trading hours"),
             ("Scope", "Preparation, repair, respray, glass repair, restorative clean"),
             ("Colour", "Matched to brand standard with sample sign-off")]),

 dict(slug="intumescent", title="Intumescent &amp; Fire Retardant Coatings",
      img="svc-intumescent.svg",
      alt="Structural steelwork receiving an intumescent coating",
      lead="Fire protection applied to structural steel and other substrates, with the "
           "documentation to prove it.",
      body=["Intumescent coatings expand under heat to insulate the steel beneath and buy the "
            "structure its specified period of fire resistance. Application quality is what "
            "makes the difference between a system that performs and one that fails inspection.",
            "We apply to manufacturers&rsquo; specifications, record dry film thickness as we go and "
            "issue the readings and photographic evidence as part of the handover pack."],
      bullets=["Structural steel fire protection to specified periods",
               "On-site remedial work to damaged or missing protection",
               "Off-site application in our own spray booth",
               "Decorative top coats over the intumescent system",
               "Dry film thickness recording and documentation"],
      specs=[("Application", "On site or off site in our 8m booth"),
             ("Records", "DFT readings, batch records, photographic evidence"),
             ("Finish", "Decorative top coat to a specified colour where required"),
             ("Sectors", "Construction, commercial, industrial, education, healthcare")]),

 dict(slug="composite-panels", title="Composite Panel Repairs",
      img="svc-composite.svg",
      alt="Composite panel repair to a clean environment elevation",
      lead="Impact damage to composite panels made good in food, pharmaceutical and other "
           "controlled environments.",
      body=["Composite panels are easily damaged by fork trucks, cages and trolleys, and a "
            "damaged panel in a hygienic environment is a compliance problem as much as a "
            "cosmetic one. We repair the damaged area and reinstate a cleanable, sealed finish "
            "in place.",
            "Works are planned around production, wash-down and audit schedules, with clean "
            "working, containment and material data sheets provided in advance."],
      bullets=["Impact and puncture damage repair to panel faces",
               "Corner, junction and door surround make-good",
               "Colour matched, cleanable finishes",
               "Coving, sealing and detail reinstatement",
               "Planned around production and hygiene schedules"],
      specs=[("Environments", "Food production, pharmaceutical, clean rooms, cold store, laboratories"),
             ("Panels", "Insulated composite wall and ceiling panels, hygienic wall systems"),
             ("Working", "Contained, clean working with documented materials"),
             ("Scheduling", "Shutdowns, wash-down windows and planned maintenance slots")]),

 dict(slug="anodised", title="Anodised &amp; Architectural Steelwork Repairs",
      img="svc-anodised.svg",
      alt="Anodised aluminium framing and architectural steelwork repair",
      lead="Anodised finishes and architectural metalwork repaired in place &mdash; the finishes "
           "most contractors assume cannot be touched.",
      body=["Anodised aluminium is notoriously unforgiving: a patch repair that is visible from "
            "ten metres is worse than the original damage. Our anodised repair techniques blend "
            "the repair into the surrounding finish so the elevation reads as one surface again.",
            "The same applies to architectural steelwork, stainless steel features and fabricated "
            "metalwork, where we repair, refinish and protect rather than replace."],
      bullets=["Anodised aluminium repair and colour blending",
               "Architectural and structural steelwork refinishing",
               "Stainless steel repair, cleaning and protection",
               "Fabricated feature metalwork make-good",
               "Balustrades, louvres, copings and pressings"],
      specs=[("Finishes", "Natural, bronze and coloured anodised, brushed and polished stainless"),
             ("Metalwork", "Architectural steel, fabrications, balustrades, louvres, copings"),
             ("Approach", "Blended repair rather than visible patching"),
             ("Location", "On site, or off site in our own facility")]),

 dict(slug="ceilings", title="Suspended Ceiling Restoration",
      img="svc-ceilings.svg",
      alt="Suspended ceiling grid and tiles being restored in a commercial interior",
      lead="Stained, discoloured and damaged suspended ceilings restored without stripping the "
           "ceiling out.",
      body=["Water ingress, nicotine, kitchen grease, age and building work leave suspended "
            "ceilings looking tired long before the tiles have failed. Restoration cleans and "
            "recoats tiles and grid in place, so the services above stay untouched and the "
            "waste stays out of the skip.",
            "Typical applications are offices between tenancies, healthcare and education "
            "premises, hotels and retail interiors."],
      bullets=["Tile and grid cleaning and recoating in place",
               "Water stain and discolouration treatment",
               "Grid colour change to match a new interior scheme",
               "Localised repair after services or fit-out works",
               "Out-of-hours working in occupied premises"],
      specs=[("Scope", "Mineral fibre and metal tiles, exposed and concealed grid"),
             ("Benefit", "No strip-out, no disturbance to services above the ceiling"),
             ("Sectors", "Commercial offices, healthcare, education, hospitality, retail"),
             ("Hours", "Evenings, weekends and shutdown periods")]),

 dict(slug="restorative-cleaning", title="Restorative Cleaning &amp; Hard Surface / SMART Repairs",
      img="svc-cleaning.svg",
      alt="Restorative clean being carried out to a stone and glass facade",
      lead="Small-area repairs and specialist cleaning that return a surface to as-new without "
           "a full refinish.",
      body=["Not every defect justifies recoating an elevation. SMART repair techniques target "
            "the damaged area alone &mdash; a scuffed door, a scratched panel, a chipped frame &mdash; "
            "and blend it back into the surrounding finish.",
            "Restorative cleaning handles what is on the surface rather than in it: construction "
            "residue, run-off staining, pollution, mineral deposits and graffiti, followed by "
            "protective treatment where it is worth applying."],
      bullets=["Small-area SMART repairs to coated and hard surfaces",
               "Post-construction and handover cleaning",
               "Pollution, run-off and mineral deposit removal",
               "Graffiti removal and anti-graffiti protection",
               "Protective treatments and ongoing maintenance visits"],
      specs=[("Surfaces", "Coated metal, glass, stone, composite, laminate, uPVC"),
             ("Repairs", "Localised, blended, colour matched"),
             ("Cleaning", "Restorative cleans, deposit removal, graffiti removal"),
             ("Aftercare", "Protective treatments and planned maintenance visits")]),
]

HEADER = """<main id="main">

<section class="hero hero--page">
  <div class="container">
    <nav aria-label="Breadcrumb">
      <ol class="breadcrumb">
        <li class="breadcrumb-item"><a href="index.html">Home</a></li>
        <li class="breadcrumb-item active" aria-current="page">Services</li>
      </ol>
    </nav>
    <div class="row align-items-end g-4">
      <div class="col-lg-7">
        <span class="eyebrow eyebrow--light">Capability</span>
        <h1 class="mb-3">Specialist spray, glass and hard surface repair</h1>
        <p class="lead mb-0">
          Ten services delivered by one directly employed team, on site or in our own
          spray facility. Everything below can be surveyed free of charge and quoted in writing.
        </p>
      </div>
      <div class="col-lg-5">
        <div class="d-flex flex-wrap gap-2 justify-content-lg-end">
          <a class="btn btn-accent" href="contact.html">Book a free survey</a>
          <a class="btn btn-outline-light-2" href="{{TEL_HREF}}"><i class="bi bi-telephone me-2"></i>{{TEL}}</a>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- Jump navigation -->
<section class="section--tight border-bottom border-ars">
  <div class="container">
    <h2 class="visually-hidden">Jump to a service</h2>
    <div class="filter-bar justify-content-lg-start">
%JUMP%
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
"""

FOOTER_HTML = """  </div>
</section>

<!-- ====================== IN-HOUSE FACILITY ====================== -->
<section class="section section--ink" id="facility">
  <div class="container">
    <div class="row g-4 g-lg-5 align-items-center">
      <div class="col-lg-6 reveal">
        <span class="eyebrow eyebrow--light">In-house facility</span>
        <h2 class="mb-3">What we can do off site</h2>
        <p class="lead">
          Some work belongs in a controlled environment. Our Canvey Island premises let us finish
          units off site, prove a coating before it is specified and train the operatives who will
          apply it.
        </p>
        <ul class="feature-list">
          <li><i class="bi bi-check-lg"></i><span><strong>8m spray booth &amp; curing facilities</strong>
            Full-length curtain wall units, replacement sections and fabrications finished under cover.</span></li>
          <li><i class="bi bi-check-lg"></i><span><strong>Testing laboratory</strong>
            Adhesion, colour and coating compatibility checked before a specification is signed off.</span></li>
          <li><i class="bi bi-check-lg"></i><span><strong>Practical training room</strong>
            Spray, glass and hard coating repair techniques taught and assessed in house.</span></li>
          <li><i class="bi bi-check-lg"></i><span><strong>Modular manpower</strong>
            Teams scaled to the programme without bringing in unknown labour.</span></li>
        </ul>
      </div>
      <div class="col-lg-6 reveal" data-reveal-delay="80">
        <div class="service-detail__figure">
          <img src="assets/img/facility.svg" width="800" height="600"
               alt="ARS UK Ltd eight-metre in-house spray booth and curing facility" loading="lazy">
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
          <h2 class="mb-2">Not sure which service you need?</h2>
          <p class="mb-0">Send a photograph and a postcode. We will tell you what is repairable,
             what is not, and what it will take.</p>
        </div>
        <div class="col-lg-4 text-lg-end">
          <a class="btn btn-accent btn-lg w-100 mb-2" href="contact.html">Request a survey</a>
          <a class="btn btn-outline-light-2 w-100" href="mailto:{{EMAIL}}">
            <i class="bi bi-envelope me-2"></i>{{EMAIL}}
          </a>
        </div>
      </div>
    </div>
  </div>
</section>

</main>
"""

def block(i, s):
    reverse = i % 2 == 1
    fig_order = "order-lg-1" if reverse else "order-lg-2"
    txt_order = "order-lg-2" if reverse else "order-lg-1"
    bullets = "\n".join(
        f'            <li><i class="bi bi-check-lg"></i><span>{b}</span></li>' for b in s["bullets"])
    specs = "\n".join(
        f'              <tr><th scope="row">{k}</th><td>{v}</td></tr>' for k, v in s["specs"])
    paras = "\n".join(f'          <p>{p}</p>' for p in s["body"])
    return f"""
    <article class="service-detail" id="{s['slug']}">
      <div class="row g-4 g-lg-5 align-items-center">
        <div class="col-lg-6 {txt_order} reveal">
          <span class="eyebrow">Service {i+1:02d}</span>
          <h2 class="mb-3">{s['title']}</h2>
          <p class="lead">{s['lead']}</p>
{paras}
          <ul class="feature-list my-4">
{bullets}
          </ul>
          <div class="table-wrap mb-4" tabindex="0">
            <table class="spec-table">
              <caption class="visually-hidden">Key details for {s['title']}</caption>
              <tbody>
{specs}
              </tbody>
            </table>
          </div>
          <a class="btn btn-brand" href="contact.html">Enquire about this service</a>
        </div>
        <div class="col-lg-6 {fig_order} reveal" data-reveal-delay="80">
          <div class="service-detail__figure">
            <img src="assets/img/{s['img']}" width="800" height="600" alt="{s['alt']}" loading="lazy">
          </div>
        </div>
      </div>
    </article>
"""

jump = "\n".join(
    f'      <a class="filter-btn" href="#{s["slug"]}">{s["title"]}</a>'
    for s in S)
html = HEADER.replace("%JUMP%", jump)
html += "".join(block(i, s) for i, s in enumerate(S))
html += FOOTER_HTML

with open(OUT, "w") as f:
    f.write(html)
print("services body written:", len(html), "bytes")
