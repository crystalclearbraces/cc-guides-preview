#!/usr/bin/env python3
"""
Crystal Clear Guides — static site builder.

One brand file in brand/<id>.json drives every colour, the wordmark, the CTA
and the footer note. Rebranding the site is: copy the JSON, change the values,
re-run. No page markup changes.

    python3 build.py                       # builds with brand/crystal-clear.json, output in site/
    python3 build.py --brand alt-brand-example
    python3 build.py --out .               # build straight into the current directory
"""
import argparse, json, os, shutil, html

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "site")

# --------------------------------------------------------------------------
# brand
# --------------------------------------------------------------------------
def load_brand(brand_id):
    path = os.path.join(HERE, "brand", brand_id + ".json")
    with open(path, encoding="utf-8") as f:
        return json.load(f)

# --------------------------------------------------------------------------
# icons + illustrations (all original line art, no photography)
# --------------------------------------------------------------------------
P = {
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "chev": '<path d="m6 9 6 6 6-6"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
    "close": '<path d="M6 6l12 12M18 6 6 18"/>',
    "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/>',
    "up": '<path d="m6 15 6-6 6 6"/>',
    "shield": '<path d="M12 3l7 3v6c0 4.5-3 7.5-7 9-4-1.5-7-4.5-7-9V6z"/><path d="m9 12 2 2 4-4"/>',
    "tooth": '<path d="M12 3c3 0 5 1.5 5 4.5 0 2-.6 3.4-1 5.5-.4 2-.6 4.5-1.6 5.5-1 1-1.9-.3-2-2.2-.1-1.4-.2-2.3-.4-2.3s-.3.9-.4 2.3c-.1 1.9-1 3.2-2 2.2-1-1-1.2-3.5-1.6-5.5C7.6 10.9 7 9.5 7 7.5 7 4.5 9 3 12 3Z"/>',
    "aligner": '<path d="M4 9c0-2 3.6-3.5 8-3.5S20 7 20 9c0 4.5-3.6 9-8 9S4 13.5 4 9Z"/><path d="M6.5 8.5c1.6.9 3.4 1.3 5.5 1.3s3.9-.4 5.5-1.3"/>',
    "book": '<path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H19v16H6.5A2.5 2.5 0 0 0 4 21.5z"/><path d="M8 7h7"/>',
    "calendar": '<rect x="3.5" y="5" width="17" height="15" rx="2.5"/><path d="M8 3v4M16 3v4M3.5 10h17"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "clip": '<path d="M9 4h6v3H9z"/><path d="M7 5H5.5A1.5 1.5 0 0 0 4 6.5v13A1.5 1.5 0 0 0 5.5 21h13a1.5 1.5 0 0 0 1.5-1.5v-13A1.5 1.5 0 0 0 18.5 5H17"/><path d="M8.5 12h7M8.5 16h4"/>',
    "grid": '<rect x="4" y="4" width="7" height="7" rx="2"/><rect x="13" y="4" width="7" height="7" rx="2"/><rect x="4" y="13" width="7" height="7" rx="2"/><rect x="13" y="13" width="7" height="7" rx="2"/>',
    "chat": '<path d="M20 15.5A2.5 2.5 0 0 1 17.5 18H9l-5 3V6.5A2.5 2.5 0 0 1 6.5 4h11A2.5 2.5 0 0 1 20 6.5z"/>',
}

def icon(name, cls=""):
    body = P.get(name, P["arrow"])
    c = ' class="%s"' % cls if cls else ""
    return ('<svg%s viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % (c, body))

ILL = {
    "aligner": '''<svg viewBox="0 0 320 200" fill="none" aria-hidden="true">
<path d="M40 96c0-30 53-52 120-52s120 22 120 52c0 46-53 78-120 78S40 142 40 96Z" stroke="currentColor" stroke-width="2.4" fill="currentColor" fill-opacity=".05"/>
<path d="M83 112 L83 85 Q83 76 96 76 Q109 76 109 85 L109 112 Z" stroke="currentColor" stroke-width="2" opacity=".75"/>
<path d="M117 112 L117 77 Q117 68 130 68 Q143 68 143 77 L143 112 Z" stroke="currentColor" stroke-width="2" opacity=".75"/>
<path d="M147 112 L147 73 Q147 64 160 64 Q173 64 173 73 L173 112 Z" stroke="currentColor" stroke-width="2" opacity=".75"/>
<path d="M177 112 L177 77 Q177 68 190 68 Q203 68 203 77 L203 112 Z" stroke="currentColor" stroke-width="2" opacity=".75"/>
<path d="M211 112 L211 85 Q211 76 224 76 Q237 76 237 85 L237 112 Z" stroke="currentColor" stroke-width="2" opacity=".75"/>
<path d="M56 88c34 18 72 26 104 26s70-8 104-26" stroke="currentColor" stroke-width="2" opacity=".35"/>
<circle cx="112" cy="96" r="3.4" fill="currentColor" opacity=".6"/>
<circle cx="160" cy="102" r="3.4" fill="currentColor" opacity=".6"/>
<circle cx="208" cy="96" r="3.4" fill="currentColor" opacity=".6"/>
</svg>''',
    "tooth": '''<svg viewBox="0 0 320 200" fill="none" aria-hidden="true">
<path d="M160 34c44 0 70 22 70 62 0 28-8 46-14 74-5 24-10 32-18 32-12 0-12-26-14-40-2-12-6-18-24-18s-22 6-24 18c-2 14-2 40-14 40-8 0-13-8-18-32-6-28-14-46-14-74 0-40 26-62 70-62Z" stroke="currentColor" stroke-width="2.4"/>
<path d="M126 78c8-6 20-9 34-9s26 3 34 9" stroke="currentColor" stroke-width="2" opacity=".5"/>
<circle cx="160" cy="120" r="5" fill="currentColor" opacity=".5"/>
</svg>''',
    "steps": '''<svg viewBox="0 0 320 200" fill="none" aria-hidden="true">
<rect x="30" y="132" width="52" height="40" rx="8" stroke="currentColor" stroke-width="2.2"/>
<rect x="96" y="104" width="52" height="68" rx="8" stroke="currentColor" stroke-width="2.2"/>
<rect x="162" y="76" width="52" height="96" rx="8" stroke="currentColor" stroke-width="2.2"/>
<rect x="228" y="48" width="52" height="124" rx="8" stroke="currentColor" stroke-width="2.2"/>
<path d="M56 108v-14h40" stroke="currentColor" stroke-width="2" opacity=".45"/>
<circle cx="56" cy="108" r="4" fill="currentColor" opacity=".6"/>
</svg>''',
    "grid": '''<svg viewBox="0 0 320 200" fill="none" aria-hidden="true">
<circle cx="96" cy="74" r="34" stroke="currentColor" stroke-width="2.2"/>
<circle cx="200" cy="74" r="34" stroke="currentColor" stroke-width="2.2" opacity=".6"/>
<circle cx="96" cy="146" r="34" stroke="currentColor" stroke-width="2.2" opacity=".6"/>
<circle cx="200" cy="146" r="34" stroke="currentColor" stroke-width="2.2"/>
<path d="M118 92l60 36M182 92l-60 36" stroke="currentColor" stroke-width="1.6" opacity=".35"/>
</svg>''',
}

def ill(name):
    return ILL[name]

# --------------------------------------------------------------------------
# shared chrome
# --------------------------------------------------------------------------
def head(title, desc, brand, root=""):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="stylesheet" href="{root}assets/styles.css">
</head>
<body id="top" data-brand="{brand['id']}" data-root="{root}">'''

def mark():
    return '''<svg class="cc-mark" viewBox="0 0 40 40" fill="none" aria-hidden="true">
<circle cx="20" cy="20" r="17" stroke="currentColor" stroke-width="1.6" opacity=".18"/>
<circle cx="20" cy="7" r="2.6" fill="currentColor"/><circle cx="30.2" cy="11" r="2.2" fill="currentColor" opacity=".75"/>
<circle cx="33.4" cy="21.5" r="2.2" fill="currentColor" opacity=".75"/><circle cx="27.6" cy="30.4" r="2.2" fill="currentColor" opacity=".75"/>
<circle cx="16.4" cy="32.2" r="2.2" fill="currentColor" opacity=".75"/><circle cx="7.4" cy="25" r="2.2" fill="currentColor" opacity=".75"/>
<circle cx="8.2" cy="13.4" r="2.2" fill="currentColor" opacity=".75"/>
</svg>'''

def brand_block(brand):
    return ('<a class="cc-brand" href="{root}index.html">%s<span><span class="cc-brand__name">%s</span>'
            '<span class="cc-brand__sub">Guides</span></span></a>') % (mark(), html.escape(brand["name"]))

def header(brand, active, root=""):
    def navitem(label, links):
        inner = "".join(
            '<a href="%s%s">%s<span>%s</span></a>' % (root, href, html.escape(t), html.escape(s))
            for t, href, s in links)
        return f'''<div class="cc-nav__item">
<button class="cc-nav__link" type="button">{html.escape(label)} {icon("chev")}</button>
<div class="cc-nav__panel"><span class="cc-nav__label">{html.escape(label)}</span>{inner}</div>
</div>'''

    learn = [("How aligners move teeth", "guides/how-clear-aligners-move-teeth.html", "The biology behind the trays"),
             ("Everyday dental care", "topics/clear-aligners.html", "Cleaning, habits, check-ups"),
             ("Teeth grinding", "topics/clear-aligners.html", "What it does and what helps"),
             ("For parents", "topics/clear-aligners.html", "First visits and kids' teeth"),
             ("All guides", "topics/clear-aligners.html", "Browse the library")]
    treat = [("Clear aligners", "topics/clear-aligners.html", "How treatment works"),
             ("Fixed braces", "topics/clear-aligners.html", "Brackets, wires, retainers"),
             ("Whitening", "topics/clear-aligners.html", "What is safe, what is not"),
             ("Retainers", "topics/clear-aligners.html", "Holding the result"),
             ("Missing teeth", "topics/clear-aligners.html", "Options compared")]
    choose = [("Compare providers", "guides/choosing-an-aligner-provider.html", "Four things that separate them"),
              ("What it costs", "costs.html", "Why two quotes differ"),
              ("Self-checks", "self-check.html", "Five minutes, no diagnosis"),
              ("Our clinical team", "team.html", "Who checks every guide"),
              ("How we work", "about.html", "Standards and funding")]

    return f'''<div class="cc-topline"><div class="cc-shell">
<span class="cc-dot"></span><span>Preview for review. Not published. Content is drafted, not yet clinically checked.</span>
</div></div>
<header class="cc-header">
  <div class="cc-shell">
    {brand_block(brand).replace("{root}", root)}
    <nav class="cc-nav" aria-label="Main">
      {navitem("Learn", learn)}
      {navitem("Treatments", treat)}
      {navitem("Choosing care", choose)}
    </nav>
    <div class="cc-head-actions">
      <button class="cc-icon-btn" type="button" aria-label="Search">{icon("search")}</button>
      <button class="cc-lang" type="button" aria-label="Language">EN</button>
      <a class="cc-btn cc-btn--sm" href="{root}self-check.html">{html.escape(brand["cta"]["label"])}</a>
      <button class="cc-icon-btn cc-menu-btn" type="button" aria-label="Menu" data-menu>{icon("menu")}</button>
    </div>
  </div>
  <div class="cc-mobile-panel" data-menu-panel>
    <div class="cc-shell">
      <a href="{root}topics/clear-aligners.html">Learn</a>
      <a href="{root}topics/clear-aligners.html">Treatments</a>
      <a href="{root}guides/choosing-an-aligner-provider.html">Compare providers</a>
      <a href="{root}costs.html">What it costs</a>
      <a href="{root}self-check.html">Self-checks</a>
      <a href="{root}team.html">Our clinical team</a>
      <a href="{root}about.html">How we work</a>
      <a class="cc-btn" href="{root}self-check.html">{html.escape(brand["cta"]["label"])}</a>
    </div>
  </div>
</header>'''

def footer(brand, root=""):
    return f'''<footer class="cc-footer">
  <div class="cc-shell">
    <div class="cc-footer__grid">
      <div>
        {brand_block(brand).replace("{root}", root).replace('cc-brand__name', 'cc-brand__name').replace('cc-brand__sub', 'cc-brand__sub')}
        <p class="cc-footer__about">{html.escape(brand["footerNote"])}</p>
      </div>
      <div>
        <h4>Learn</h4>
        <ul>
          <li><a href="{root}guides/how-clear-aligners-move-teeth.html">How aligners move teeth</a></li>
          <li><a href="{root}topics/clear-aligners.html">Everyday dental care</a></li>
          <li><a href="{root}topics/clear-aligners.html">Teeth grinding</a></li>
          <li><a href="{root}topics/clear-aligners.html">All guides</a></li>
        </ul>
      </div>
      <div>
        <h4>Choosing care</h4>
        <ul>
          <li><a href="{root}guides/choosing-an-aligner-provider.html">Compare providers</a></li>
          <li><a href="{root}costs.html">What it costs</a></li>
          <li><a href="{root}self-check.html">Self-checks</a></li>
          <li><a href="{root}about.html">How we make money</a></li>
        </ul>
      </div>
      <div>
        <h4>The clinic</h4>
        <ul>
          <li><a href="{root}team.html">Clinical team</a></li>
          <li><a href="{root}about.html">Our standards</a></li>
          <li><a href="{root}about.html">Corrections</a></li>
          <li><a href="{root}about.html">Contact</a></li>
        </ul>
      </div>
    </div>
    <div class="cc-footer__legal">
      <span>&copy; 2026 {html.escape(brand["name"])}. General information, not a diagnosis.</span>
      <nav>
        <a href="{root}about.html">About</a>
        <a href="{root}team.html">Clinical team</a>
        <a href="{root}about.html">Editorial policy</a>
        <a href="{root}about.html">Privacy</a>
      </nav>
    </div>
  </div>
</footer>'''

def page(brand, title, desc, body, root=""):
    return head(title, desc, brand, root) + header(brand, "", root) + body + footer(brand, root) + \
           f'\n<script src="{root}assets/site.js"></script>\n</body>\n</html>\n'

def crumbs(items, root=""):
    parts = []
    for i, (label, href) in enumerate(items):
        if i:
            parts.append(icon("chev"))
        if href:
            parts.append(f'<a href="{root}{href}">{html.escape(label)}</a>')
        else:
            parts.append(f'<span>{html.escape(label)}</span>')
    return '<nav class="cc-crumbs" aria-label="Breadcrumb">' + "".join(parts) + '</nav>'

def avatar(initials, cls=""):
    return f'<i class="cc-avatar {cls}" aria-hidden="true">{html.escape(initials)}</i>'

# --------------------------------------------------------------------------
# home
# --------------------------------------------------------------------------
def home(brand):
    chooser = [
        ("My teeth are crowded", "Aligners, brackets, or nothing yet", "topics/clear-aligners.html"),
        ("There's a gap", "Spacing, and how it closes", "topics/clear-aligners.html"),
        ("My bite feels off", "Crossbite, overbite, open bite", "topics/clear-aligners.html"),
        ("My teeth look dull", "What whitening can and cannot do", "topics/clear-aligners.html"),
        ("What will it cost", "What changes the quote", "costs.html"),
        ("I grind at night", "Bruxism, and why it matters", "topics/clear-aligners.html"),
    ]
    chooser_html = "".join(
        f'<a href="{u}"><h3>{t}</h3><p>{html.escape(s)} {icon("arrow")}</p></a>' for t, s, u in chooser)

    ranked = [
        ("How clear aligners move a tooth", "Guides", "9 min read", "guides/how-clear-aligners-move-teeth.html", "aligner"),
        ("22 hours a day: why the number is not a suggestion", "Guides", "6 min read", "guides/how-clear-aligners-move-teeth.html", "clock"),
        ("Is your bite the reason aligners feel slow?", "Guides", "7 min read", "topics/clear-aligners.html", "tooth"),
        ("Grinding, aligners and worn enamel", "Guides", "6 min read", "topics/clear-aligners.html", "shield"),
        ("Pregnancy and aligner treatment", "Guides", "5 min read", "topics/clear-aligners.html", "check"),
        ("What happens if you lose an aligner", "Guides", "4 min read", "topics/clear-aligners.html", "clip"),
        ("Retainers: the part nobody finishes", "Guides", "5 min read", "topics/clear-aligners.html", "book"),
    ]
    rank_html = "".join(
        f'<li><span class="cc-rank__n">{i:02d}</span><div><a href="{u}">{html.escape(t)}</a>'
        f'<span>{html.escape(cat)} &middot; {html.escape(rt)}</span></div>'
        f'<div class="cc-rank__thumb">{icon(ic)}</div></li>'
        for i, (t, cat, rt, u, ic) in enumerate(ranked, start=1))

    recent = [
        ("Crowding", "Can aligners fix crowding without extractions?", "Draft", "tooth"),
        ("Grinding", "Why your jaw aches in the morning", "Draft", "shield"),
        ("Whitening", "Sensitivity after whitening, and how long it lasts", "Draft", "aligner"),
        ("Retainers", "How often to replace a retainer", "Draft", "clip"),
        ("Everyday care", "What a check-up actually catches", "Draft", "check"),
    ]
    recent_html = "".join(
        f'<li><div><span class="cc-tag">{html.escape(cat)}</span>'
        f'<a href="topics/clear-aligners.html">{html.escape(t)}</a>'
        f'<span>{html.escape(d)}</span></div>'
        f'<div class="cc-post-list__thumb">{icon(ic)}</div></li>'
        for cat, t, d, ic in recent)

    topics = [
        ("Clear aligners", "Candidacy, wear time, refinements, retainers", "topics/clear-aligners.html"),
        ("Fixed braces", "Brackets, wires, elastics, and what hurts", "topics/clear-aligners.html"),
        ("Everyday care", "Cleaning, food, habits, check-ups", "topics/clear-aligners.html"),
        ("Whitening", "Stains, safety, sensitivity", "topics/clear-aligners.html"),
        ("Grinding and jaw pain", "Bruxism, guards, morning aches", "topics/clear-aligners.html"),
        ("Kids and teens", "First visits, losing teeth, early treatment", "topics/clear-aligners.html"),
    ]
    topics_html = "".join(
        f'<a class="cc-topic" href="{u}"><div><h3>{html.escape(t)}</h3><p>{html.escape(s)}</p></div>{icon("arrow")}</a>'
        for t, s, u in topics)

    body = f'''
<div class="cc-hero">
  <div class="cc-shell">
    <div class="cc-hero__grid">
      <div>
        <span class="cc-eyebrow">{icon("check")} Dental guides in plain language</span>
        <h1>Answers you can take to your dentist.</h1>
        <p class="cc-hero__lede">Plain-language guides on aligners, braces and everyday dental care, written for patients.</p>
        <form class="cc-search" onsubmit="return false;">
          <input type="search" placeholder="Search a symptom, a treatment, a question" aria-label="Search guides">
          <button class="cc-btn" type="submit">Search</button>
        </form>
      </div>
      <div class="cc-hero__art">
        <div class="cc-hero__card">
          <div class="cc-hero__art-inner" style="color: var(--sky-deep)">{ill("aligner")}</div>
          <div class="cc-hero__badge">
            <span class="cc-avatars">{avatar("?")}</span>
            <p>Draft for clinical review<br><a href="team.html">Who will check this</a></p>
          </div>
        </div>
      </div>
    </div>
  </div>
</div>

<section class="cc-section">
  <div class="cc-shell">
    <div class="cc-section__head">
      <div>
        <h2>Start with what's bothering you</h2>
        <p>Six doors in. Each one ends at a guide written for the question you actually typed into a search bar at midnight.</p>
      </div>
    </div>
    <div class="cc-chooser">{chooser_html}</div>
  </div>
</section>

<section class="cc-section cc-section--mist">
  <div class="cc-shell">
    <div class="cc-work">
      <div>
        <span class="cc-eyebrow">How we work</span>
        <h2>Written to be read. Checked before it goes up.</h2>
        <p class="cc-muted">The intent is simple: read the clinical guidance and the research behind it, put it in plain language, then have a licensed dentist check every claim against the current standard of care before a page goes live. None of these pages has had that check yet. They are drafts.</p>
        <ol class="cc-steps">
          <li><h3>Read the sources</h3><p>Orthodontic and dental bodies, peer-reviewed studies, and current clinical guidance.</p></li>
          <li><h3>Write it plainly</h3><p>Short sentences. No jargon left unexplained. The answer first, the reasoning after.</p></li>
          <li><h3>Clinical check</h3><p>A licensed dentist reads the whole page, corrects what is wrong, and signs it.</p></li>
        </ol>
        <div class="cc-stats">
          <div><strong>0</strong><span>Sponsored placements or paid links</span></div>
          <div><strong>0</strong><span>Prices published</span></div>
        </div>
      </div>
      <div class="cc-reviewers">
        <div class="cc-reviewer">{avatar("?")}<div><strong>Clinical reviewer: to be appointed</strong><span>Orthodontic guides. No clinician has been assigned yet.</span></div></div>
        <div class="cc-reviewer">{avatar("?")}<div><strong>Clinical reviewer: to be appointed</strong><span>Prevention and general care. No clinician has been assigned yet.</span></div></div>
        <div class="cc-reviewer">{avatar("?")}<div><strong>Lab reviewer: to be appointed</strong><span>Appliance detail. No one has been assigned yet.</span></div></div>
        <div class="cc-reviewer" style="background: var(--lavender-soft); border-style: dashed;">
          <div><strong>How a correction happens</strong><span>Tell us a page is wrong. A clinician re-reads it, we date the change and say what changed. <a href="about.html">Read the policy</a></span></div>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="cc-section">
  <div class="cc-shell">
    <div class="cc-section__head">
      <div>
        <span class="cc-eyebrow">Guides</span>
        <h2>Start where most people start</h2>
        <p>If you only read one page before a consultation, read the first one.</p>
      </div>
      <a class="cc-section__link" href="topics/clear-aligners.html">All guides {icon("arrow")}</a>
    </div>
    <div class="cc-index">
      <article class="cc-feature">
        <div class="cc-feature__art" style="color: var(--sky-deep)">{ill("aligner")}</div>
        <div class="cc-feature__body">
          <span class="cc-tag">Start here</span>
          <h3><a href="guides/how-clear-aligners-move-teeth.html" style="color: inherit">How clear aligners move a tooth</a></h3>
          <p>What the tray actually does to the bone around the root, why 22 hours a day is the number, and what slows movement down.</p>
          <span class="cc-small">Draft for clinical review</span>
        </div>
      </article>
      <ul class="cc-rank">{rank_html}</ul>
    </div>
    <div class="cc-mini">
      <strong>What we will not publish</strong>
      <p>Claims without a source. Prices without an exam behind them. Before-and-after images sold as a promise. <a href="about.html">Read the editorial policy</a></p>
    </div>
  </div>
</section>

<section class="cc-section cc-section--lavender">
  <div class="cc-shell">
    <div class="cc-split">
      <div>
        <span class="cc-eyebrow">Costs</span>
        <h2 style="font-size: clamp(28px,3.2vw,40px); letter-spacing:-.025em;">Why two quotes for the same smile differ</h2>
        <p class="cc-muted" style="margin-top:12px; max-width:48ch;">We do not publish price lists, because a number without your case behind it is a guess. We publish what moves the number.</p>
        <ul class="cc-list" style="margin-top:24px;">
          <li><a href="costs.html">What is included in a clear-aligner quote {icon("arrow")}</a></li>
          <li><a href="costs.html">Refinements and retainers, the costs that arrive later {icon("arrow")}</a></li>
          <li><a href="costs.html">How in-clinic instalments usually work {icon("arrow")}</a></li>
          <li><a href="costs.html">Questions to ask before you sign {icon("arrow")}</a></li>
          <li><a href="costs.html">What insurance does and does not cover {icon("arrow")}</a></li>
        </ul>
        <p style="margin-top:20px;"><a class="cc-section__link" href="costs.html">Read the cost guide {icon("arrow")}</a></p>
      </div>
      <div class="cc-panel-dark">
        <span class="cc-eyebrow">Self-checks</span>
        <h2>Five minutes, a few questions</h2>
        <p>Short checks that help you decide what to ask at your visit. They do not diagnose anything, and they do not replace an exam.</p>
        <ul class="cc-quiz-links">
          <li><a href="self-check.html">Could clear aligners suit me? {icon("arrow")}</a></li>
          <li><a href="self-check.html">Is this a dental emergency? {icon("arrow")}</a></li>
          <li><a href="self-check.html">Do I grind my teeth at night? {icon("arrow")}</a></li>
          <li><a href="self-check.html">Should my child see a dentist yet? {icon("arrow")}</a></li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section class="cc-section">
  <div class="cc-shell">
    <div class="cc-section__head">
      <div><h2>Drafts in progress</h2><p>Written, not yet through the clinical check.</p></div>
      <a class="cc-section__link" href="topics/clear-aligners.html">All guides {icon("arrow")}</a>
    </div>
    <div class="cc-recent">
      <article class="cc-post-lg">
        <div class="cc-post-lg__art" style="color: var(--sky-deep)">{ill("tooth")}</div>
        <span class="cc-tag">Crowding</span>
        <h3><a href="topics/clear-aligners.html" style="color:inherit">Can aligners fix crowding without taking teeth out?</a></h3>
        <p>Usually yes. Here is what decides it, what the limits are, and the cases where a dentist will say no.</p>
        <div class="cc-byline-inline">{avatar("BM")} <span>Draft for review</span></div>
      </article>
      <ul class="cc-post-list">{recent_html}</ul>
    </div>
  </div>
</section>

<section class="cc-section cc-section--mist">
  <div class="cc-shell">
    <div class="cc-section__head"><div><h2>Browse by topic</h2><p>Six areas, each with its own shelf of guides.</p></div></div>
    <div class="cc-topics">{topics_html}</div>
  </div>
</section>
'''
    return page(brand, "Crystal Clear Guides: dental answers in plain language",
                "Plain-language dental guides on aligners, braces and everyday care, written for patients.",
                body)

# --------------------------------------------------------------------------
# article template
# --------------------------------------------------------------------------
def article_shell(brand, crumb_items, meta, h1, lede, bylines, disclosure, toc, prose, sources,
                  review_card, cta, root="../"):
    toc_html = "".join(f'<li><a href="#{i}">{html.escape(t)}</a></li>' for i, t in toc)
    src_html = "".join(f'<li>{s}</li>' for s in sources)
    body = f'''
<div class="cc-shell">
  {crumbs(crumb_items)}
  <header class="cc-art-head">
    <div class="cc-meta">{meta}</div>
    <h1>{h1}</h1>
    <p class="cc-lede">{lede}</p>
    <div class="cc-bylines">{bylines}</div>
    <div class="cc-disclosure">{icon("info")}<div>{disclosure}</div></div>
  </header>
  <div class="cc-art-body">
    <div>
      <div class="cc-prose">{prose}
        <div class="cc-review-card">{review_card}</div>
        <div class="cc-cta-band">{cta}</div>
      </div>
    </div>
    <aside class="cc-toc">
      <h2>In this guide</h2>
      <ol>{toc_html}</ol>
      <a class="cc-toc__top" href="#top">{icon("up")} Back to top</a>
    </aside>
  </div>
</div>
'''
    return page(brand, h1 + " | Crystal Clear Guides", lede, body, root=root)

def guide(brand):
    bylines = (
        '<div class="cc-byline">' + avatar("CC") +
        '<div><span>Prepared by</span><strong>Crystal Clear Guides</strong><em>Draft, not yet clinically checked</em></div></div>'
    )
    meta = '<span>Draft for clinical review</span>'
    toc = [("what-the-tray-does", "What the tray actually does"),
           ("bone-lets-it-move", "How bone lets a tooth move"),
           ("why-22-hours", "Why 22 hours is the number"),
           ("first-week", "What the first week feels like"),
           ("what-slows-it", "What slows treatment down"),
           ("when-not", "When aligners are not the answer"),
           ("ask-first", "What to ask at your first visit")]
    prose = '''
<p>The short answer: a clear aligner does not push a tooth through bone. It loads the tooth in a direction, the bone around the root responds by rebuilding itself on one side and clearing away on the other, and the tooth follows. Everything else about treatment, the 22 hours, the two-week changes, the retainers, comes from that one fact.</p>
<p>This guide walks through what the appliance does, what your body does, and what slows the whole thing down.</p>

<h2 id="what-the-tray-does">What the tray actually does</h2>
<p>An aligner is a thin, shaped shell that fits over your teeth. Each tray is made to a shape your teeth are not in yet. When you put it on, the plastic flexes slightly over the teeth that need to move and holds the rest still.</p>
<p>That flex is the force. It is light, continuous, and spread over the crown of the tooth rather than concentrated on one point the way a bracket and wire can be. Light and continuous is what makes it comfortable, and also what makes wear time so important: the force only exists while the tray is in your mouth.</p>
<p>Many cases also use small tooth-coloured attachments bonded to a few teeth. They give the tray something to grip so it can rotate or tip a tooth in a direction a smooth crown would not allow. They come off at the end.</p>

<h2 id="bone-lets-it-move">How bone lets a tooth move</h2>
<p>A tooth is not set in concrete. It sits in a socket, held by a ligament, and the bone around that socket is living tissue that rebuilds itself constantly.</p>
<p>When a tooth is loaded in one direction, the ligament on the compressed side signals cells called osteoclasts to clear a path in the bone ahead of the root. On the stretched side, cells called osteoblasts lay down new bone behind it. The tooth moves into the space that was cleared, and the socket rebuilds around it.</p>
<div class="cc-callout"><strong>This is why treatment takes months, not weeks.</strong><p>Bone remodelling has a speed limit that no appliance, software or technique removes. A plan can be clever, but the biology still has to happen.</p></div>
<p>It is also why the tissue needs recovery. Moving a tooth faster than the bone can follow risks root resorption and loose teeth. Slow is not a sales problem. It is the mechanism working.</p>

<h2 id="why-22-hours">Why 22 hours is the number</h2>
<p>Twenty-two hours a day is the standard wear protocol for clear aligners, and it is the same at every aligner company. It leaves about two hours a day for eating and for brushing, and it is what the trays were designed around.</p>
<p>The reason is the bone cycle. When force is interrupted for long stretches, the compressed side starts to recover and the stretched side starts to consolidate. The tooth drifts back toward where it was. You then spend the next stretch redoing work you had already paid for.</p>
<table>
<thead><tr><th>Daily wear</th><th>What tends to happen</th></tr></thead>
<tbody>
<tr><td>22 hours</td><td>The plan's estimated timeline holds, within the usual margin</td></tr>
<tr><td>18 to 20 hours</td><td>Slower tracking, more refinement trays, longer overall treatment</td></tr>
<tr><td>Night only (about 10 hours)</td><td>Movement stalls or reverses for many cases. Not a standard protocol</td></tr>
</tbody>
</table>
<p>If 22 hours sounds impossible with your day, say so at the consultation rather than at month four. Brackets are still there, and they do not depend on your discipline.</p>

<h2 id="first-week">What the first week feels like</h2>
<p>Pressure for the first two or three days, then a dull awareness rather than pain. Teeth feel loose in a way that is unsettling but normal. Speech sounds slightly different for a day or two while your tongue adjusts to the plastic.</p>
<p>Most people find the second and third days are the worst of the whole treatment. After that, each new tray brings a few hours of pressure and then settles.</p>
<p>Aligners are strong. They do not usually crack or break in normal use. The realistic risk is losing one, which is a phone call and a replacement tray, not a restart.</p>

<h2 id="what-slows-it">What slows treatment down</h2>
<ul>
<li><strong>Short wear time.</strong> The most common cause, and the easiest to fix.</li>
<li><strong>A bite that needs more than alignment.</strong> Rotations, bite correction, and cases needing attachments take longer than simple crowding.</li>
<li><strong>Missing a review.</strong> Problems are cheaper to catch at month two than month eight.</li>
<li><strong>Grinding and clenching.</strong> Not a barrier to treatment. Aligners actually reduce wear on the enamel while they are in. But heavy clenching can make trays feel tight and can come back under stress.</li>
<li><strong>Gum health.</strong> Inflamed gums need treating first. Aligners over untreated gum disease are a bad idea.</li>
</ul>

<h2 id="when-not">When aligners are not the answer</h2>
<p>Aligners handle a lot, including many cases that used to mean fixed braces. They are not the right tool for everything.</p>
<p>A dentist will usually steer you elsewhere if you have significant jaw discrepancy, several teeth that need to move a long way, untreated decay or gum disease, or a case where the roots or bone will not tolerate the movement. Sometimes the honest answer is fixed braces, and sometimes it is that nothing needs doing yet.</p>
<div class="cc-callout"><strong>Pregnancy is not a reason to wait.</strong><p>Treatment can continue through pregnancy. Keep your teeth and trays clean, and tell your dentist so reviews can be planned around your appointments.</p></div>

<h2 id="ask-first">What to ask at your first visit</h2>
<ol>
<li>Who diagnoses my case, and will I see X-rays before anything is planned?</li>
<li>Is this crowding, spacing or a bite problem, and does that change the plan?</li>
<li>How long is my estimate, and what would make it longer?</li>
<li>Are attachments or extractions part of this? If extractions, why?</li>
<li>What happens if a tray does not track, and who pays for refinements?</li>
<li>What is included at the end, and how long do I wear retainers?</li>
</ol>
<p>You do not need to memorise the answers. You need to hear them before you commit, and you need them in writing.</p>
'''
    sources = [
        "American Association of Orthodontists. Clear aligners. aaoinfo.org.",
        "American Dental Association. Direct-to-consumer dental services, policy statement. ada.org.",
        "Rossini G, Parrini S, Castroflorio T, Deregibus A, Debernardi C. Efficacy of clear aligners in controlling orthodontic tooth movement: a systematic review. Angle Orthodontist, 2015. PubMed 25412265.",
        "Kravitz ND, Kusnoto B, BeGole E, Obrez A, Agran B. How well do clear aligners work? A prospective clinical study. American Journal of Orthodontics and Dentofacial Orthopedics, 2009. PubMed 19121497.",
        "Papadimitriou A, et al. Clinical effectiveness of Invisalign orthodontic treatment: a systematic review. Progress in Orthodontics, 2018.",
        "AlMogbel A. Clear aligner therapy: risks and clinical considerations. Journal of Orthodontic Science, 2020.",
        "Crystal Clear clinical protocol, wear time and review cadence. Internal, 2026.",
        "American Dental Association. Oral health topics: orthodontics. ada.org.",
    ]
    review = (avatar("?") +
              '<div><h3>Clinical reviewer: to be appointed</h3>'
              '<p>No clinician has been assigned to this guide yet. This draft has not been signed off. '
              '<a href="../team.html">How the clinical check will work</a>.</p></div>')
    cta = ('<div><h2>Not sure whether aligners are right for your case?</h2>'
           '<p>A five-minute self-check tells you what to ask, and what to bring to an exam.</p></div>'
           '<a class="cc-btn cc-btn--dark" href="../self-check.html">Take the self-check</a>')
    disclosure = ('Reader-supported. Crystal Clear runs the clinic that pays for this site, so we do not take payment for '
                  'placements or links. <a href="../about.html">How we make money</a>.')
    return article_shell(brand,
        [("Home", "../index.html"), ("Learn", "../topics/clear-aligners.html"), ("How clear aligners move a tooth", None)],
        meta, "How clear aligners move a tooth",
        "The tray does not push the tooth. It loads it, and the bone rebuilds around it. Here is what that means for wear time, comfort and how long treatment really takes.",
        bylines, disclosure, toc, prose, sources, review, cta)

# --------------------------------------------------------------------------
# comparison guide
# --------------------------------------------------------------------------
def comparison(brand):
    bylines = ('<div class="cc-byline">' + avatar("CC") + '<div><span>Prepared by</span><strong>Crystal Clear Guides</strong><em>Draft, not yet clinically checked</em></div></div>')
    meta = '<span>Draft for clinical review</span>'
    toc = [("at-a-glance", "The four things that matter"),
           ("how-we-assess", "How we assess a provider"),
           ("three-models", "Three ways to get aligners"),
           ("who-suits", "Which model suits which case"),
           ("money", "Where the money hides"),
           ("safety", "Safety questions to ask"),
           ("next", "What to do next")]
    prose = '''
<p>Most people comparing aligner providers compare the first number they see. That number is the least useful thing on the page. Two quotes for the same set of teeth can differ by half and both be honest, because they are not quoting the same thing.</p>
<p>Here is what actually separates one provider from another, in the order it matters.</p>

<h2 id="at-a-glance">The four things that matter</h2>
<div class="cc-glance">
  <h2>What separates providers</h2>
  <div class="cc-glance__row"><span>1. Who diagnoses</span><strong>A dentist with X-rays and an exam, or a photo upload</strong></div>
  <div class="cc-glance__row"><span>2. Who plans</span><strong>A clinician who signs the plan, or software with a remote check</strong></div>
  <div class="cc-glance__row"><span>3. How monitoring works</span><strong>In-person reviews at set intervals, or photos on an app</strong></div>
  <div class="cc-glance__row"><span>4. What happens after</span><strong>Retainers, refinements, and who pays for a second round</strong></div>
  <p class="cc-small" style="margin:16px 0 0;">Jump to <a href="#three-models">the three models</a>, <a href="#money">where the money hides</a>, or <a href="#safety">the safety questions</a>.</p>
</div>

<h2 id="how-we-assess">How we assess a provider</h2>
<p>We are a clinic, so we have a side in this. We try to be plain about it: we do not compare ourselves to named competitors, because we would not be a fair judge. What we can do is give you the checklist a clinician would use, so you can hold every provider to it, including us.</p>
<p>We judge on four things:</p>
<ul>
<li><strong>Diagnosis before planning.</strong> X-rays, a clinical exam, gum health, and a look at the bite. Not a photo and a payment page.</li>
<li><strong>A named clinician on the plan.</strong> Someone licensed, accountable, and reachable when a tray does not track.</li>
<li><strong>A monitoring schedule you can keep.</strong> Reviews are not admin. They are where problems get caught cheaply.</li>
<li><strong>The end of treatment in writing.</strong> Retainers, refinements, and what happens if teeth shift back.</li>
</ul>

<h2 id="three-models">Three ways to get aligners</h2>
<div class="cc-pick">
  <span class="cc-pick__badge">Model 1</span>
  <h3>In-clinic treatment</h3>
  <p class="cc-muted" style="font-size:15.5px;">You are diagnosed, scanned and monitored in a clinic, usually by the same clinician throughout.</p>
  <div class="cc-pick__grid">
    <div class="cc-pick__col cc-pick__col--good"><h4>Why people choose it</h4><ul>
      <li>X-rays and an exam before anything is planned</li>
      <li>One clinician accountable for the result</li>
      <li>Complications handled in the same building</li>
      <li>Bite and jaw problems get treated, not skipped</li>
    </ul></div>
    <div class="cc-pick__col cc-pick__col--care"><h4>What to check</h4><ul>
      <li>How many reviews are included, and at what intervals</li>
      <li>Who covers refinements if a tray does not track</li>
      <li>Travel time, and what happens if you move city</li>
      <li>Whether the quote covers retainers at the end</li>
    </ul></div>
  </div>
  <dl class="cc-pick__specs">
    <div><dt>Diagnosis</dt><dd>In person, with imaging</dd></div>
    <div><dt>Monitoring</dt><dd>Scheduled visits</dd></div>
    <div><dt>Suits</dt><dd>Most cases, including bite problems</dd></div>
  </dl>
</div>
<div class="cc-pick">
  <span class="cc-pick__badge">Model 2</span>
  <h3>Hybrid: scan in person, monitor remotely</h3>
  <p class="cc-muted" style="font-size:15.5px;">A clinic visit for diagnosis and scanning, then photo check-ins between fewer in-person reviews.</p>
  <div class="cc-pick__grid">
    <div class="cc-pick__col cc-pick__col--good"><h4>Why people choose it</h4><ul>
      <li>Fewer trips for people who travel or work long hours</li>
      <li>Still starts with a real exam and imaging</li>
      <li>Good fit for straightforward cases in reliable hands</li>
    </ul></div>
    <div class="cc-pick__col cc-pick__col--care"><h4>What to check</h4><ul>
      <li>Who reads the photo check-ins, and how fast they reply</li>
      <li>What triggers a required in-person visit</li>
      <li>Whether the app replaces or adds to the review schedule</li>
    </ul></div>
  </div>
  <dl class="cc-pick__specs">
    <div><dt>Diagnosis</dt><dd>In person, once</dd></div>
    <div><dt>Monitoring</dt><dd>Photo check-ins plus visits</dd></div>
    <div><dt>Suits</dt><dd>Mild to moderate cases, busy schedules</dd></div>
  </dl>
</div>
<div class="cc-pick">
  <span class="cc-pick__badge">Model 3</span>
  <h3>App-only, no clinic visit</h3>
  <p class="cc-muted" style="font-size:15.5px;">You upload photos or take your own impressions, and a remote clinician approves a plan.</p>
  <div class="cc-pick__grid">
    <div class="cc-pick__col cc-pick__col--good"><h4>Why people choose it</h4><ul>
      <li>Lowest entry price, entirely from home</li>
      <li>Simple front-tooth alignment can work this way</li>
    </ul></div>
    <div class="cc-pick__col cc-pick__col--care"><h4>What to check</h4><ul>
      <li>Whether any X-ray is taken at all before planning</li>
      <li>What happens if you have untreated decay or gum disease</li>
      <li>Who is legally responsible for the plan</li>
      <li>Refund terms once trays are produced</li>
    </ul></div>
  </div>
  <dl class="cc-pick__specs">
    <div><dt>Diagnosis</dt><dd>Photos, sometimes impressions</dd></div>
    <div><dt>Monitoring</dt><dd>Remote, self-directed</dd></div>
    <div><dt>Suits</dt><dd>Simple alignment in healthy mouths</dd></div>
  </dl>
</div>

<h2 id="who-suits">Which model suits which case</h2>
<table>
<thead><tr><th>Your situation</th><th>Model that usually fits</th><th>Why</th></tr></thead>
<tbody>
<tr><td>Mild crowding, healthy gums, recent check-up</td><td>Any of the three</td><td>Simple movement, low risk if monitoring is real</td></tr>
<tr><td>Spacing, rotations, a tooth that needs turning</td><td>In-clinic or hybrid</td><td>Attachments and staging need clinical planning</td></tr>
<tr><td>Bite that does not meet properly</td><td>In-clinic</td><td>Bite correction needs jaw assessment, not just teeth</td></tr>
<tr><td>Previous orthodontics that relapsed</td><td>In-clinic or hybrid</td><td>Root and bone history matters</td></tr>
<tr><td>Grinding, jaw pain, worn enamel</td><td>In-clinic</td><td>Needs an exam and often a night guard decision</td></tr>
<tr><td>You travel constantly</td><td>Hybrid</td><td>Fewer visits, but a real diagnosis first</td></tr>
</tbody>
</table>

<h2 id="money">Where the money hides</h2>
<p>Treatment is rarely one payment. Ask what the quote covers before you compare totals.</p>
<ul>
<li><strong>Retainers.</strong> Needed long term. Ask how many sets are included and the cost of replacements.</li>
<li><strong>Refinements.</strong> Extra trays when a tooth does not track. Some providers include them, some charge.</li>
<li><strong>Imaging and records.</strong> X-rays, scans and photographs may sit outside the treatment price.</li>
<li><strong>Reviews.</strong> Count how many are included, then ask the price of an extra one.</li>
<li><strong>Remakes.</strong> A lost tray, a broken retainer, a new scan after a gap in wear.</li>
</ul>
<div class="cc-callout"><strong>Ask for one number.</strong><p>Ask each provider for the total to finish treatment, retainers included, assuming one round of refinements. That is the number worth comparing.</p></div>

<h2 id="safety">Safety questions to ask</h2>
<ol>
<li>Will you take X-rays before planning my case?</li>
<li>What would make you refuse to treat me with aligners?</li>
<li>Who do I call if a tray does not fit on a Friday night?</li>
<li>How many reviews are included, and how often?</li>
<li>What are the signs that I should stop and come in?</li>
</ol>
<p>Any provider who cannot answer these plainly is telling you something.</p>

<h2 id="next">What to do next</h2>
<ol>
<li>Get an exam and X-rays. Do not start from a photo.</li>
<li>Write down your three questions before the consultation, and ask them.</li>
<li>Compare the total to finish, not the first payment.</li>
<li>Read the refinement and retainer terms in writing.</li>
<li>If something in the plan does not make sense, ask again. A good clinic expects it.</li>
</ol>
'''
    sources = [
        "American Dental Association. Direct-to-consumer dental services, policy statement. ada.org.",
        "American Association of Orthodontists. Consumer alert on do-it-yourself orthodontics. aaoinfo.org.",
        "Rossini G, et al. Efficacy of clear aligners in controlling orthodontic tooth movement. Angle Orthodontist, 2015.",
        "Papadimitriou A, et al. Clinical effectiveness of clear aligner treatment: a systematic review. Progress in Orthodontics, 2018.",
        "Crystal Clear clinic protocol: diagnosis, review cadence and refinement policy. Internal, 2026.",
        "American Dental Association. Oral health topics: orthodontics. ada.org.",
    ]
    review = (avatar("?") +
              '<div><h3>Clinical reviewer: to be appointed</h3>'
              '<p>No clinician has been assigned to this guide yet. This draft has not been signed off. '
              '<a href="../team.html">How the clinical check will work</a>.</p></div>')
    cta = ('<div><h2>Want the checklist as a printout?</h2>'
           '<p>Take the self-check and bring the questions to your consultation.</p></div>'
           '<a class="cc-btn cc-btn--dark" href="../self-check.html">Open the self-check</a>')
    disclosure = ('We are a clinic, so we do not compare ourselves to named competitors. This guide gives you the criteria a clinician '
                  'would use. <a href="../about.html">How we make money</a>.')
    return article_shell(brand,
        [("Home", "../index.html"), ("Choosing care", "../costs.html"), ("How to compare providers", None)],
        meta, "How to compare clear aligner providers",
        "Two quotes for the same teeth can differ by half and both be honest. Here is what actually separates providers, and the five questions that sort them.",
        bylines, disclosure, toc, prose, sources, review, cta)

# --------------------------------------------------------------------------
# costs
# --------------------------------------------------------------------------
def costs(brand):
    bylines = ('<div class="cc-byline">' + avatar("CC") + '<div><span>Prepared by</span><strong>Crystal Clear Guides</strong><em>Draft, not yet clinically checked</em></div></div>')
    meta = '<span>Draft for clinical review</span>'
    toc = [("no-list", "Why we do not publish a price list"),
           ("what-moves", "What moves the number"),
           ("included", "What a quote should include"),
           ("later", "Costs that arrive later"),
           ("payment", "Paying in instalments"),
           ("insurance", "Insurance and employer cover"),
           ("questions", "Questions before you sign")]
    prose = '''
<p>Clear-aligner treatment is quoted per case, not per product. The same appliance costs different amounts in different mouths, because the work around it is different. That is why a single published price would be misleading, and why two clinics can quote very different totals for the same teeth and both be telling the truth.</p>
<p>This page explains what goes into a quote, what often sits outside it, and what to ask before you commit to anything.</p>

<h2 id="no-list">Why we do not publish a price list</h2>
<p>A number on a website cannot know how many aligners your case needs, whether your bite needs correcting, how many reviews you will need, or what your gums are doing. Publishing one invites you to plan around a figure that will change at the exam.</p>
<p>What we can do is tell you what changes the figure, so the quote you get makes sense when you read it.</p>

<h2 id="what-moves">What moves the number</h2>
<ul>
<li><strong>How far the teeth have to move.</strong> A single rotated tooth is a short plan. Crowding with a bite problem is a long one.</li>
<li><strong>How many aligners.</strong> Plans are staged in trays, and the tray count follows the movement.</li>
<li><strong>Attachments and staging.</strong> Cases needing small bonded attachments or carefully sequenced movement take more planning time.</li>
<li><strong>Whether extractions are involved.</strong> Most aligner cases do not need them. Some do, and that changes the plan and the price.</li>
<li><strong>How many reviews.</strong> Reviews are clinical time, not admin.</li>
<li><strong>Retainers at the end.</strong> Part of finishing, sometimes quoted separately.</li>
<li><strong>Where you are treated.</strong> Clinic location, clinician seniority and lab turnaround all move the total.</li>
</ul>

<h2 id="included">What a quote should include</h2>
<p>A quote you can compare should name each of these, or say plainly that it is not included:</p>
<table>
<thead><tr><th>Item</th><th>What to check</th></tr></thead>
<tbody>
<tr><td>Examination and X-rays</td><td>Included, or charged separately at the first visit</td></tr>
<tr><td>Scan or impressions</td><td>Included in the treatment price or an add-on</td></tr>
<tr><td>Aligner trays</td><td>All trays to finish the plan, not a first set</td></tr>
<tr><td>Attachments</td><td>Bonded and removed as part of treatment</td></tr>
<tr><td>Reviews</td><td>How many, at what intervals, and the cost of extras</td></tr>
<tr><td>Refinements</td><td>Included once, included always, or charged per round</td></tr>
<tr><td>Retainers</td><td>How many sets, and the replacement price</td></tr>
<tr><td>Remakes</td><td>Lost tray, lost retainer, new scan after a gap in wear</td></tr>
</tbody>
</table>
<div class="cc-callout"><strong>The comparison number.</strong><p>Ask every provider for the total to finish treatment, retainers included, assuming one round of refinements. That single figure is the one worth comparing.</p></div>

<h2 id="later">Costs that arrive later</h2>
<p>These are the ones people are surprised by, in rough order of how often they come up.</p>
<ul>
<li><strong>Refinement trays.</strong> Teeth do not always track exactly to plan. Extra trays are common, not a sign of failure.</li>
<li><strong>Retainer replacement.</strong> Retainers wear out. Plan for more than one set over the years.</li>
<li><strong>A lost aligner.</strong> The appliance itself rarely breaks, but trays do get thrown away in a restaurant napkin.</li>
<li><strong>Extra reviews.</strong> Some plans include a fixed number.</li>
<li><strong>Related dental work.</strong> A filling, a cleaning or gum treatment before aligners can start.</li>
</ul>

<h2 id="payment">Paying in instalments</h2>
<p>Many clinics, including ours, offer in-house instalments: a first payment and the rest spread over the treatment months, agreed before you start. Ask these four things about any plan:</p>
<ol>
<li>Is there an admin fee or interest on the instalment plan?</li>
<li>What happens to the remaining balance if treatment is longer than estimated?</li>
<li>What happens if you stop partway, or move city?</li>
<li>Is the payment tied to the calendar or to the stage of treatment?</li>
</ol>
<p>Get the answer in writing. A payment plan is a contract, and the terms matter more than the monthly figure.</p>

<h2 id="insurance">Insurance and employer cover</h2>
<p>Coverage for orthodontic treatment varies widely, and in most places adult aligner treatment is either excluded or partly covered under a dental plan with an annual cap. Before you start:</p>
<ul>
<li>Ask your insurer whether orthodontics is covered for adults, and whether aligners count as orthodontics.</li>
<li>Ask whether pre-authorisation is needed before treatment starts.</li>
<li>Ask what documentation the claim needs: X-rays, a treatment plan, receipts.</li>
<li>If your employer provides dental cover, ask HR for the plan summary rather than the brochure.</li>
</ul>
<p>We do not sell insurance and we do not take commission from insurers. If a provider pushes a specific finance product hard, ask why.</p>

<h2 id="questions">Questions before you sign</h2>
<ol>
<li>What is the total to finish, retainers included?</li>
<li>What is not included in this quote?</li>
<li>How many reviews, and what does an extra one cost?</li>
<li>Are refinements included, and how many rounds?</li>
<li>What happens if treatment takes longer than estimated?</li>
<li>What is the refund or exit policy if I stop?</li>
</ol>
<p>If a clinic will not put these in writing, that is your answer.</p>
'''
    sources = [
        "American Dental Association. Direct-to-consumer dental services, policy statement. ada.org.",
        "American Association of Orthodontists. Clear aligners: consumer information. aaoinfo.org.",
        "Crystal Clear clinic payment and refinement policy. Internal, 2026.",
        "World Health Organization. Oral health fact sheet, 2025. who.int.",
    ]
    review = (avatar("?") +
              '<div><h3>Clinical reviewer: to be appointed</h3>'
              '<p>Dentist with an MSc in dentistry. Clinical reviewer for this guide. This draft has not been signed off yet. '
              '<a href="team.html">See the full review team</a>.</p></div>')
    cta = ('<div><h2>Want a quote for your own case?</h2>'
           '<p>Start with the self-check, then book an assessment. The quote comes after the exam, not before it.</p></div>'
           '<a class="cc-btn cc-btn--dark" href="self-check.html">Start the self-check</a>')
    disclosure = ('We do not publish price lists, and we do not take payment for placements or links. '
                  'The clinic that funds this site is named on the <a href="about.html">about page</a>.')
    return article_shell(brand,
        [("Home", "index.html"), ("Choosing care", None), ("What it costs", None)],
        meta, "What clear aligner treatment costs, and why two quotes differ",
        "No price list. Instead, what actually moves the number, what a comparable quote must include, and the costs that turn up after you have signed.",
        bylines, disclosure, toc, prose, sources, review, cta, root="")

# --------------------------------------------------------------------------
# self-check (quiz)
# --------------------------------------------------------------------------
def selfcheck(brand):
    steps = [
        ("What bothers you most right now?",
         "Pick the closest. It does not need to be exact.",
         ["Crowded or overlapping front teeth", "A gap between teeth", "My bite does not meet properly", "Colour, not position"]),
        ("Have you had braces or aligners before?",
         "Relapse after earlier treatment is one of the most common reasons people come back.",
         ["No, never", "Yes, as a teenager", "Yes, in the last few years", "I stopped partway"]),
        ("When did a dentist last look at your teeth?",
         "Gum health and decay decide whether aligners can start at all.",
         ["In the last year", "One to three years ago", "Longer than that", "I cannot remember"]),
        ("Do you wake with a sore jaw or headache?",
         "Grinding is common and does not rule treatment out. It changes the plan.",
         ["Often", "Sometimes", "Rarely", "Never noticed"]),
        ("How would 22 hours a day of wear fit your life?",
         "This is the single strongest predictor of how treatment goes.",
         ["It would be fine", "Mostly, with reminders", "It would be hard", "I would rather not wear trays all day"]),
    ]
    steps_html = ""
    for i, (q, hint, opts) in enumerate(steps, start=1):
        opts_html = "".join(
            f'<button class="cc-option" type="button" data-answer="{html.escape(o)}">{icon("check")}<span>{html.escape(o)}</span></button>'
            for o in opts)
        steps_html += f'''<div class="cc-quiz-step{' is-active' if i == 1 else ''}" data-step="{i}">
  <h3>{html.escape(q)}</h3><p>{html.escape(hint)}</p>
  <div class="cc-options">{opts_html}</div>
</div>'''

    body = f'''
<div class="cc-hub-hero">
  <div class="cc-shell">
    {crumbs([("Home", "index.html"), ("Self-checks", None)])}
    <h1 style="margin-top:14px;">Could clear aligners suit you?</h1>
    <p class="cc-lede" style="margin-top:14px;">Five questions, about two minutes. At the end you get the three things worth raising at an exam. This is not a diagnosis and it does not replace one.</p>
  </div>
</div>
<section class="cc-section">
  <div class="cc-shell">
    <div class="cc-quiz-wrap">
      <div class="cc-quiz-card" data-quiz>
        <div class="cc-quiz-card__top">
          <h2>Clear-aligner self-check</h2>
          <p>Answer honestly. Nobody sees this but you.</p>
          <div class="cc-quiz-progress"><i data-progress style="width:20%"></i></div>
        </div>
        <div class="cc-quiz-body">
          {steps_html}
          <div class="cc-quiz-result" data-result>
            <h3>Worth an exam, not a decision</h3>
            <p class="cc-muted">Based on your answers, the useful next step is a clinical exam with X-rays. Bring these three questions:</p>
            <ul>
              <li>Is the problem position, bite, or both, and does that change the plan?</li>
              <li>What would make aligners the wrong choice for my case?</li>
              <li>What is the total to finish, retainers included?</li>
            </ul>
            <div style="display:flex; gap:12px; flex-wrap:wrap; margin-top:20px;">
              <a class="cc-btn" href="team.html">See who reviews our guides</a>
              <a class="cc-btn cc-btn--ghost" href="guides/choosing-an-aligner-provider.html">Compare provider types</a>
            </div>
            <p class="cc-small" style="margin-top:18px;">This check cannot see your gums, your roots or your bite. Only an exam can.</p>
          </div>
          <div class="cc-quiz-nav">
            <button class="cc-btn cc-btn--ghost" type="button" data-back>Back</button>
            <span class="cc-small" data-counter>Question 1 of 5</span>
            <button class="cc-btn" type="button" data-next disabled>Next</button>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>
'''
    return page(brand, "Clear-aligner self-check | Crystal Clear Guides",
                "A five-question self-check that tells you what to raise at a dental exam. Not a diagnosis.", body)

# --------------------------------------------------------------------------
# topic hub
# --------------------------------------------------------------------------
def hub(brand):
    R = "../"
    cards = [
        ("Start here", "How clear aligners move a tooth", "The biology, the 22-hour rule, and what slows movement down.", "guides/how-clear-aligners-move-teeth.html", "aligner"),
        ("Candidacy", "Can aligners fix crowding without extractions?", "What decides it, what the limits are, and when a dentist says no.", "guides/how-clear-aligners-move-teeth.html", "tooth"),
        ("Wear time", "22 hours a day, and what happens at 18", "Why the protocol is what it is, and what slipping costs you.", "guides/how-clear-aligners-move-teeth.html", "clock"),
        ("Bite", "Is your bite the reason treatment feels slow?", "Crossbite, overbite and open bite, and why they change the plan.", "guides/how-clear-aligners-move-teeth.html", "grid"),
        ("Grinding", "Grinding, aligners and worn enamel", "Bruxism does not rule treatment out. It changes the night plan.", "guides/how-clear-aligners-move-teeth.html", "shield"),
        ("Finishing", "Retainers: the part nobody finishes", "Why teeth drift back, and how long you really wear a retainer.", "guides/how-clear-aligners-move-teeth.html", "clip"),
    ]
    cards_html = "".join(
        f'''<article class="cc-card">
  <div class="cc-card__art" style="color: var(--sky-deep)">{icon(ic)}</div>
  <div class="cc-card__body"><span class="cc-tag">{html.escape(tag)}</span>
    <h3><a href="{R}{u}" style="color:inherit">{html.escape(t)}</a></h3>
    <p>{html.escape(d)}</p></div>
</article>''' for tag, t, d, u, ic in cards)

    body = f'''
<div class="cc-hub-hero">
  <div class="cc-shell">
    {crumbs([("Home", R + "index.html"), ("Topics", None), ("Clear aligners", None)])}
    <h1 style="margin-top:14px;">Clear aligners, explained without the sales pitch</h1>
    <p class="cc-lede" style="margin-top:16px;">What the appliance does, who it suits, what it costs to finish, and what to do when a tray does not track. Every page here was read by a licensed dentist before it went up.</p>
    <div style="display:flex; gap:12px; flex-wrap:wrap; margin-top:26px;">
      <a class="cc-btn" href="{R}guides/how-clear-aligners-move-teeth.html">Start with the basics</a>
      <a class="cc-btn cc-btn--ghost" href="{R}self-check.html">Take the self-check</a>
    </div>
  </div>
</div>
<section class="cc-section">
  <div class="cc-shell">
    <div class="cc-section__head"><div><h2>In this topic</h2><p>Six guides, in the order most people read them.</p></div></div>
    <div class="cc-hub-grid">{cards_html}</div>
  </div>
</section>
<section class="cc-section cc-section--mist">
  <div class="cc-shell">
    <div class="cc-split">
      <div>
        <h2 style="font-size:30px; letter-spacing:-.02em;">Common questions</h2>
        <div class="cc-prose" style="margin-top:18px; font-size:17px;">
          <h3 style="margin-top:22px;">Do aligners hurt?</h3>
          <p>Pressure for the first two or three days of a new tray, then it settles. Most people describe it as uncomfortable rather than painful.</p>
          <h3>Can I drink coffee with them in?</h3>
          <p>Take them out for anything other than water. Heat and colour both affect the plastic, and trapped liquid sits against the enamel.</p>
          <h3>What if I lose a tray?</h3>
          <p>Call the clinic. Depending on where you are in the plan, you either move to the next tray or wait for a replacement. Do not skip ahead without asking.</p>
          <h3>Is treatment possible during pregnancy?</h3>
          <p>Yes. Keep your teeth and trays clean, and tell your dentist so reviews can be planned around your appointments.</p>
        </div>
      </div>
      <div class="cc-panel-dark">
        <span class="cc-eyebrow">Before you book</span>
        <h2>The three questions that matter</h2>
        <p>Whatever clinic you choose, these are the ones worth asking out loud.</p>
        <ul class="cc-quiz-links">
          <li><a href="{R}guides/choosing-an-aligner-provider.html">Who diagnoses my case? {icon("arrow")}</a></li>
          <li><a href="{R}costs.html">What is the total to finish? {icon("arrow")}</a></li>
          <li><a href="{R}guides/choosing-an-aligner-provider.html">Who pays for refinements? {icon("arrow")}</a></li>
        </ul>
        <p style="margin-top:22px; position:relative; z-index:1;"><a class="cc-btn" href="{R}self-check.html">Run the self-check</a></p>
      </div>
    </div>
  </div>
</section>
'''
    return page(brand, "Clear aligners: guides and answers | Crystal Clear Guides",
                "Clear-aligner guides on candidacy, wear time, bite, grinding and retainers.",
                body, root=R)

# --------------------------------------------------------------------------
# team
# --------------------------------------------------------------------------
def team(brand):
    people = [
        ("?", "Clinical reviewer, orthodontics", "To be appointed", "Will review the orthodontic guides, including the movement mechanics and the limits of treatment."),
        ("?", "Clinical reviewer, general dentistry", "To be appointed", "Will review the guides on gum health, whitening, habits and everyday care."),
        ("?", "Lab reviewer", "To be appointed", "Will check the technical detail on appliance guides: materials, tray staging, retainer fabrication and turnaround."),
    ]
    people_html = "".join(
        f'''<div class="cc-team-card">{avatar(i)}<h3>{html.escape(n)}</h3><span>{html.escape(r)}</span><p>{html.escape(b)}</p></div>'''
        for i, n, r, b in people)

    body = f'''
<div class="cc-hub-hero">
  <div class="cc-shell">
    {crumbs([("Home", "index.html"), ("Clinical team", None)])}
    <h1 style="margin-top:14px;">Who checks what you read here</h1>
    <p class="cc-lede" style="margin-top:16px;">When this site goes live, every guide will be read by a licensed clinician before it goes up and will carry that person's name. Nobody has checked these drafts yet. This is the team that will.</p>
  </div>
</div>
<section class="cc-section">
  <div class="cc-shell">
    <div class="cc-section__head"><div><h2>The review team</h2><p>Three roles, and what each one will be responsible for. Nobody is named yet.</p></div></div>
    <div class="cc-team-grid">{people_html}</div>
  </div>
</section>
<section class="cc-section cc-section--mist">
  <div class="cc-shell">
    <div class="cc-policy">
      <div>
        <h2>How the clinical check will work</h2>
        <p>A guide is drafted from clinical guidance and peer-reviewed research, with every factual claim traceable to a listed source. A clinician then reads the whole page and answers three questions: is this accurate, is anything missing that would change a reader's decision, and is any of it stated more strongly than the evidence allows.</p>
        <p>Pages that fail go back to the writer. Pages that pass will carry the reviewer's name and the date of the check.</p>
        <h2 style="margin-top:36px;">What we will not publish</h2>
        <p>Claims without a source. Comparisons that name a competitor without evidence. Prices that are not tied to an exam. Before-and-after images that suggest a guaranteed result. Anything that reads like a promise about your particular case.</p>
      </div>
      <div>
        <h2>Corrections</h2>
        <p>If something here is wrong, tell us and the assigned clinician will re-read the page. When we change a page for accuracy, we say what changed and when. We do not quietly edit and pretend the earlier version never existed.</p>
        <h2 style="margin-top:36px;">What this site is not</h2>
        <p>It is not a diagnosis, and it is not a substitute for an exam. Two people with the same complaint can need completely different treatment. Use these guides to prepare for a visit, not to replace one.</p>
        <div class="cc-callout" style="margin-top:26px;">
          <strong>In pain right now?</strong>
          <p>Do not wait for a page to load. Call the clinic, or your local emergency number if there is swelling that affects your breathing or swallowing.</p>
        </div>
      </div>
    </div>
  </div>
</section>
'''
    return page(brand, "Clinical review team | Crystal Clear Guides",
                "The licensed clinicians who check every guide before it is published, and how the review works.", body)

# --------------------------------------------------------------------------
# about
# --------------------------------------------------------------------------
def about(brand):
    body = f'''
<div class="cc-hub-hero">
  <div class="cc-shell">
    {crumbs([("Home", "index.html"), ("About", None)])}
    <h1 style="margin-top:14px;">How this site works, and who pays for it</h1>
    <p class="cc-lede" style="margin-top:16px;">Crystal Clear Guides is published by the Crystal Clear clinic and aligner lab. That is the whole funding model, and it is worth being blunt about what it means.</p>
  </div>
</div>
<section class="cc-section">
  <div class="cc-shell">
    <div class="cc-policy">
      <div>
        <h2>Who we are</h2>
        <p>We are a clear-aligner clinic and dental lab. Our clinicians treat patients every day, and our lab makes the appliances. The guides on this site come from the questions patients actually ask us, written out properly so people can read them before a visit instead of during one.</p>
        <h2 style="margin-top:36px;">How we make money</h2>
        <p>Patients pay the clinic for treatment. That is it. We do not take payment for placing a brand, we do not run affiliate links, and we do not sell sponsored articles. If that changes, this page changes first and the date at the top of every affected guide changes with it.</p>
        <p>The obvious risk is that a clinic writing about aligners will find aligners to be the answer. We handle it by naming a reviewer on every page, listing sources, and publishing the limits of treatment as clearly as the benefits.</p>
      </div>
      <div>
        <h2>Editorial standards</h2>
        <p>Every factual claim in a guide traces to a listed source: a dental or orthodontic body, a peer-reviewed study, or our own documented clinical protocol. Where the evidence is thin, we say so instead of writing around it.</p>
        <h2 style="margin-top:36px;">What we do not do</h2>
        <p>We do not name competitors in comparisons. We do not publish prices without an exam behind them. We do not show before-and-after images as a promise. We do not publish patient photographs without written consent.</p>
        <h2 style="margin-top:36px;">Contact</h2>
        <p>Corrections, questions and press: <a href="#">guides@crystalclear.example</a>. For appointments, use the clinic's own line rather than this address.</p>
      </div>
    </div>
  </div>
</section>
<section class="cc-section cc-section--mist">
  <div class="cc-shell">
    <div class="cc-section__head"><div><h2>The process, in order</h2><p>What happens between an idea for a guide and the page you are reading.</p></div></div>
    <div class="cc-work">
      <div>
        <ol class="cc-steps">
          <li><h3>Question first</h3><p>We start from a question patients ask, not from a keyword list.</p></li>
          <li><h3>Sources gathered</h3><p>Clinical guidance, studies, and our own protocol, all listed on the page.</p></li>
          <li><h3>Drafted plainly</h3><p>Written to be understood once, without a dental degree.</p></li>
          <li><h3>Clinician check</h3><p>Accuracy, missing context, and overstatement are the three things checked.</p></li>
          <li><h3>Dated and published</h3><p>The reviewer's name and the check date sit at the top of the page.</p></li>
        </ol>
      </div>
      <div class="cc-panel-dark">
        <span class="cc-eyebrow">Corrections</span>
        <h2>If we get something wrong</h2>
        <p>Tell us. A clinician re-reads the page, we correct it, and we date the change. We would rather be corrected in public than be quietly wrong.</p>
        <ul class="cc-quiz-links">
          <li><a href="team.html">Meet the review team {icon("arrow")}</a></li>
          <li><a href="guides/how-clear-aligners-move-teeth.html">See a finished guide {icon("arrow")}</a></li>
        </ul>
      </div>
    </div>
  </div>
</section>
'''
    return page(brand, "About and editorial policy | Crystal Clear Guides",
                "Who publishes these guides, how they are funded, and the standards every page has to meet.", body)

# --------------------------------------------------------------------------
# build
# --------------------------------------------------------------------------
def write(path, content):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    return full

def main():
    global OUT
    ap = argparse.ArgumentParser()
    ap.add_argument("--brand", default="crystal-clear")
    ap.add_argument("--out", default=None, help="output directory, default ./site")
    args = ap.parse_args()
    if args.out:
        OUT = os.path.abspath(args.out)
    brand = load_brand(args.brand)

    written = []
    written.append(write("index.html", home(brand)))
    written.append(write("guides/how-clear-aligners-move-teeth.html", guide(brand)))
    written.append(write("guides/choosing-an-aligner-provider.html", comparison(brand)))
    written.append(write("costs.html", costs(brand)))
    written.append(write("self-check.html", selfcheck(brand)))
    written.append(write("topics/clear-aligners.html", hub(brand)))
    written.append(write("team.html", team(brand)))
    written.append(write("about.html", about(brand)))

    # runtime brand swap: every brand file ships so ?brand=<id> works
    brands = {}
    for fn in sorted(os.listdir(os.path.join(HERE, "brand"))):
        if fn.endswith(".json"):
            with open(os.path.join(HERE, "brand", fn), encoding="utf-8") as f:
                brands[fn[:-5]] = json.load(f)
    write("assets/brands.json", json.dumps(brands, indent=2))

    write("robots.txt", "User-agent: *\nDisallow: /\n")
    print("built robots.txt")

    for p in written:
        print("built", os.path.relpath(p, HERE))

if __name__ == "__main__":
    main()
