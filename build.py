"""Erzeugt die statische Website nach ./site.  Aufruf: python build.py"""
import hashlib, html, json, os, shutil
from datetime import date
from content import (SITE, NAV, SERVICE_BLOCKS, PRICE_GROUPS, SERVICE_PAGES, PROBLEMS, SOLUTION,
                     WHY, STEPS, FAQ, REVIEWS, REVIEW_TEASERS, FEATURED_BLOCKS,
                     HOURS, HOURS_LD, ANFAHRT)

ROOT = os.path.dirname(os.path.abspath(__file__))
# IndexNow (Bing, Yandex …): Schlüsseldatei liegt unter /<key>.txt
INDEXNOW_KEY = "0e60aae4cd5cc976cfe633afac623641"
OUT = os.path.join(ROOT, "site")
e = html.escape
S = SITE
ADDR = f"{S['street']}, {S['zip']} {S['city']}"
MAPS_Q = "Rat+%26+Tat+EDV+Service,+Jakobistra%C3%9Fe+42,+30163+Hannover"
GOOGLE_MAPS = f"https://www.google.com/maps/search/?api=1&query={MAPS_Q}"
APPLE_MAPS = f"https://maps.apple.com/?q=Rat+%26+Tat+EDV+Service&address=Jakobistra%C3%9Fe+42,+30163+Hannover&ll={S['lat']},{S['lon']}"
GOOGLE_REVIEWS = "https://www.google.com/maps/search/?api=1&query=" + MAPS_Q

# ---------------------------------------------------------------- Icons (Strichgrafiken, 24×24)
ICONS = {
    "phone": '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.8 19.8 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.12 4.18 2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/>',
    "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/>',
    "pin": '<path d="M21 10c0 7-9 13-9 13S3 17 3 10a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/>',
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
    "wifi": '<path d="M5 12.55a11 11 0 0 1 14.08 0M1.42 9a16 16 0 0 1 21.16 0M8.53 16.11a6 6 0 0 1 6.95 0"/><circle cx="12" cy="20" r="1"/>',
    "printer": '<path d="M6 9V2h12v7M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><rect x="6" y="14" width="12" height="8" rx="1"/>',
    "screen": '<rect x="4" y="4" width="16" height="11" rx="1.5"/><path d="M2 19h20"/>',
    "os": '<rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 21h8M12 17v4M12 6v8M8 10h8"/>',
    "fan": '<path d="M9.59 4.59A2 2 0 1 1 11 8H2m10.59 11.41A2 2 0 1 0 14 16H2m15.73-8.27A2.5 2.5 0 1 1 19.5 12H2"/>',
    "move": '<path d="m17 1 4 4-4 4"/><path d="M3 11V9a4 4 0 0 1 4-4h14M7 23l-4-4 4-4"/><path d="M21 13v2a4 4 0 0 1-4 4H3"/>',
    "backup": '<path d="M22 12H2M5.45 5.11 2 12v6a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-6l-3.45-6.89A2 2 0 0 0 16.76 4H7.24a2 2 0 0 0-1.79 1.11z"/><path d="M6 16h.01M10 16h.01"/>',
    "tools": '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>',
    "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
    "arrow": '<path d="M5 12h14M12 5l7 7-7 7"/>',
    "remote": '<path d="M2 16.1A5 5 0 0 1 5.9 20M2 12.05A9 9 0 0 1 9.95 20M2 8V6a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2h-6"/><path d="M2 20h.01"/>',
    "briefcase": '<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/>',
    "menu": '<path d="M3 6h18M3 12h18M3 18h18"/>',
    "alert": '<path d="M10.29 3.86 1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"/><path d="M12 9v4M12 17h.01"/>',
    "user": '<path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
}
STAR = '<svg class="star" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01z"/></svg>'


def icon(name, cls="i"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'


def hours_html(cls="hours"):
    rows = "".join(f"<tr><th scope=row>{e(d)}</th><td>{e(t)}</td></tr>" for d, t in HOURS)
    return f'<table class="{cls}">{rows}</table>'


def stars(n=5):
    return f'<span class="stars" aria-label="{n} von 5 Sternen">{STAR * n}</span>'


# ---------------------------------------------------------------- Strukturierte Daten
def business_ld():
    return {
        "@context": "https://schema.org",
        "@type": ["LocalBusiness", "ProfessionalService"],
        "@id": S["base_url"] + "/#business",
        "name": S["name"],
        "alternateName": ["Rat und Tat EDV Service", "Rat + Tat EDV Service Hannover"],
        "slogan": "schnell · kundig · nah",
        "description": "Datenrettung, Display-Reparatur, PC- und Laptop-Reparatur, Virenentfernung, Windows-Installation, Drucker-, Glasfaser- und WLAN-Einrichtung in Hannover – vor Ort, in der Werkstatt in der List oder per Fernwartung.",
        "url": S["base_url"] + "/",
        "logo": S["base_url"] + "/assets/logo.jpg",
        "image": [S["base_url"] + "/assets/logo.jpg", S["base_url"] + "/assets/inhaber.jpg"],
        "telephone": S["phone_tel"],
        "email": S["email"],
        "founder": {"@type": "Person", "name": S["owner"]},
        "address": {"@type": "PostalAddress", "streetAddress": S["street"], "postalCode": S["zip"],
                    "addressLocality": S["city"], "addressRegion": "Niedersachsen", "addressCountry": "DE"},
        "geo": {"@type": "GeoCoordinates", "latitude": S["lat"], "longitude": S["lon"]},
        "hasMap": GOOGLE_MAPS,
        "areaServed": [{"@type": "City", "name": n} for n in
                       ["Hannover", "Laatzen", "Garbsen", "Langenhagen"]] +
                      [{"@type": "Place", "name": f"Hannover-{n}"} for n in
                       ["List", "Oststadt", "Linden", "Bothfeld", "Misburg", "Vahrenwald", "Mitte"]],
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": d, "opens": o, "closes": c}
                                      for d, o, c in HOURS_LD],
        "priceRange": "€€",
        "knowsLanguage": ["de", "en"],
        "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": p["h1"],
                        "url": f"{S['base_url']}/{p['slug']}/"}} for p in SERVICE_PAGES],
    }


def breadcrumb_ld(trail):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": S["base_url"] + u} for i, (u, n) in enumerate(trail)]}


def faq_ld():
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}


def service_ld(p):
    return {"@context": "https://schema.org", "@type": "Service", "name": p["h1"], "serviceType": p["nav"],
            "description": p["desc"], "url": f"{S['base_url']}/{p['slug']}/",
            "provider": {"@id": S["base_url"] + "/#business"},
            "areaServed": {"@type": "City", "name": "Hannover"}}


# ---------------------------------------------------------------- Layout
def layout(path, title, desc, body, ld=(), css_v=""):
    canonical = S["base_url"] + path
    nav = "".join(
        f'<li><a href="{u}"{" aria-current=page" if u == path or (u != "/" and path.startswith(u)) else ""}>{e(n)}</a></li>'
        for u, n in NAV)
    svc_links = "".join(f'<li><a href="/{p["slug"]}/">{e(p["nav"])}</a></li>' for p in SERVICE_PAGES)
    ld_html = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    return f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canonical}">
<meta name="theme-color" content="#ffd400">
<meta property="og:type" content="website">
<meta property="og:locale" content="de_DE">
<meta property="og:site_name" content="{e(S['name'])}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{S['base_url']}/assets/logo.jpg">
<meta name="geo.region" content="DE-NI">
<meta name="geo.placename" content="Hannover">
<meta name="geo.position" content="{S['lat']};{S['lon']}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="stylesheet" href="/assets/style.css?v={css_v}">
{ld_html}
</head>
<body>
<a class="skip" href="#inhalt">Zum Inhalt springen</a>
<header class="site-header">
  <div class="wrap header-row">
    <a class="brand" href="/" aria-label="{e(S['name'])} – Startseite">
      <img class="brand-logo" src="/assets/logo-header.jpg" width="464" height="152" alt="Rat + Tat – schnell · kundig · nah">
      <span class="brand-sub">EDV Service Hannover</span>
    </a>
    <details class="menu">
      <summary aria-label="Menü">{icon('menu')}</summary>
      <nav aria-label="Hauptnavigation"><ul>{nav}</ul></nav>
    </details>
    <nav class="nav-desktop" aria-label="Hauptnavigation"><ul>{nav}</ul></nav>
    <a class="btn btn-call header-call" href="tel:{S['phone_tel']}">{icon('phone')}<span>{S['phone']}</span></a>
  </div>
</header>
<main id="inhalt">
{body}
</main>
<section class="cta-band">
  <div class="wrap cta-row">
    <div>
      <h2>Rufen Sie an und vereinbaren Sie einen schnellen Termin</h2>
      <p>Vor Ort in Hannover, in der Werkstatt in der List oder per Fernwartung.</p>
    </div>
    <div class="cta-actions">
      <a class="btn btn-dark" href="tel:{S['phone_tel']}">{icon('phone')} {S['phone']}</a>
      <a class="btn btn-outline-dark" href="tel:{S['mobile_tel']}">{icon('phone')} {S['mobile']}</a>
    </div>
  </div>
</section>
<footer class="site-footer">
  <div class="wrap footer-grid">
    <div>
      <p class="footer-brand"><span class="brand-mark">RAT<span class="brand-plus">+</span>TAT</span></p>
      <p class="muted">schnell · kundig · nah</p>
      <address>
        <strong>{e(S['name'])}</strong><br>
        Inhaber {e(S['owner'])}<br>
        {e(S['street'])}<br>{S['zip']} {S['city']}-{S['district']}
      </address>
    </div>
    <div>
      <h3>Kontakt</h3>
      <ul class="plain">
        <li><a href="tel:{S['phone_tel']}">Tel. {S['phone']}</a></li>
        <li><a href="tel:{S['mobile_tel']}">Mobil {S['mobile']}</a></li>
        <li><a href="mailto:{S['email']}">{S['email']}</a></li>
      </ul>
      <h3 class="footer-sub">Öffnungszeiten</h3>
      {hours_html("hours hours-footer")}
    </div>
    <div>
      <h3>Leistungen</h3>
      <ul class="plain">{svc_links}<li><a href="/leistungen/">Alle Leistungen</a></li></ul>
    </div>
    <div>
      <h3>Rat &amp; Tat</h3>
      <ul class="plain">
        <li><a href="/ueber-mich/">Über mich</a></li>
        <li><a href="/bewertungen/">Kundenbewertungen</a></li>
        <li><a href="/kontakt/">Kontakt &amp; Anfahrt</a></li>
        <li><a href="/impressum/">Impressum</a></li>
        <li><a href="/datenschutz/">Datenschutz</a></li>
      </ul>
    </div>
  </div>
  <div class="wrap footer-bottom"><p>© {date.today().year} {e(S['name'])} · {e(ADDR)}</p></div>
</footer>
<nav class="callbar" aria-label="Schnellkontakt">
  <a href="tel:{S['phone_tel']}">{icon('phone')}<span>Anrufen</span></a>
  <a href="mailto:{S['email']}">{icon('mail')}<span>E-Mail</span></a>
  <a href="/kontakt/">{icon('pin')}<span>Anfahrt</span></a>
</nav>
</body>
</html>
"""


def ul(items, cls="checks"):
    mark = icon('check') if cls == "checks" else '<i class="dot" aria-hidden="true"></i>'
    return f'<ul class="{cls}">' + "".join(f"<li>{mark}<span>{e(x)}</span></li>" for x in items) + "</ul>"


def crumbs(trail):
    parts = []
    for i, (u, n) in enumerate(trail):
        parts.append(f'<a href="{u}">{e(n)}</a>' if i < len(trail) - 1 else f'<span aria-current="page">{e(n)}</span>')
    return '<nav class="crumbs" aria-label="Brotkrumen">' + " <span aria-hidden=true>/</span> ".join(parts) + "</nav>"


def review_card(name, when, text, short=None):
    body = "".join(f"<p>{e(p)}</p>" for p in (short or text).split("\n"))
    return f"""<figure class="review">
  {stars()}
  <blockquote>{body}</blockquote>
  <figcaption><strong>{e(name)}</strong><span>Google-Rezension · {e(when)}</span></figcaption>
</figure>"""


# ---------------------------------------------------------------- Seiten
def page_home():
    cards = "".join(f"""<article class="card{' card-featured' if ic in FEATURED_BLOCKS else ''}">
  {'<span class="card-tag">Schwerpunkt</span>' if ic in FEATURED_BLOCKS else ''}
  <div class="card-icon">{icon(ic)}</div>
  <h3>{t}</h3>
  {ul(items, 'dots')}
  {f'<a class="more" href="{link}">Mehr erfahren {icon("arrow")}</a>' if link else ''}
</article>""" for ic, t, items, link in SERVICE_BLOCKS)
    steps = "".join(f'<li><span class="step-no">{i + 1}</span><h3>{e(t)}</h3><p>{e(d)}</p></li>' for i, (t, d) in enumerate(STEPS))
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in FAQ)
    teasers = "".join(review_card(REVIEWS[i][0], REVIEWS[i][1], REVIEWS[i][2], short) for i, short in REVIEW_TEASERS)
    quick = "".join(f'<a class="chip" href="/{p["slug"]}/">{icon(p["icon"])}{e(p["nav"])}</a>' for p in SERVICE_PAGES)
    body = f"""
<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <p class="eyebrow">{icon('pin')} IT-Service in Hannover-List</p>
      <h1>PC-Reparatur Hannover – <span class="hl">schnelle Hilfe</span> vom PC-Service</h1>
      <p class="lead">Computer-Reparatur-Sofortservice und mobiler Computer-Reparaturdienst für kleine Firmen und Privathaushalte. Mit {S['years']}n Berufserfahrung – vor Ort, in der Werkstatt oder per Fernwartung.</p>
      <div class="focus">
        <a class="focus-item" href="/datenrettung-hannover/">{icon('backup')}<span><strong>Datenrettung</strong><small>Festplatte, SSD, USB-Stick, Speicherkarte</small></span></a>
        <a class="focus-item" href="/laptop-reparatur-hannover/">{icon('screen')}<span><strong>Display-Reparatur</strong><small>Displaytausch bei Notebooks</small></span></a>
      </div>
      <div class="hero-actions">
        <a class="btn btn-primary" href="tel:{S['phone_tel']}">{icon('phone')} {S['phone']}</a>
        <a class="btn btn-ghost" href="/leistungen/">Alle Leistungen {icon('arrow')}</a>
      </div>
      <ul class="trust">
        <li>{stars()}<span>4,8 von 5 Sternen bei über 130 Google-Bewertungen</span></li>
        <li>{icon('clock')}<span>Reparatur spätestens am folgenden Werktag</span></li>
      </ul>
    </div>
    <aside class="hero-card" aria-label="Kontakt">
      <div class="hero-badge" aria-hidden="true">+</div>
      <p class="hero-card-title">Soforthilfe anfragen</p>
      <a class="contact-line" href="tel:{S['phone_tel']}">{icon('phone')}<span><small>Telefon</small>{S['phone']}</span></a>
      <a class="contact-line" href="tel:{S['mobile_tel']}">{icon('phone')}<span><small>Mobil</small>{S['mobile']}</span></a>
      <a class="contact-line" href="mailto:{S['email']}">{icon('mail')}<span><small>E-Mail</small>{S['email']}</span></a>
      <a class="contact-line" href="/kontakt/">{icon('pin')}<span><small>Werkstatt</small>{e(S['street'])}, {S['zip']} {S['city']}</span></a>
      <div class="hero-card-note">{icon('clock')}<div><strong>Öffnungszeiten</strong>{hours_html()}<small>Vor-Ort-Termine nach Vereinbarung – dringende Aufträge zuerst.</small></div></div>
    </aside>
  </div>
  <div class="wrap quick">{quick}</div>
</section>

<section class="section" id="leistungen">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Leistungen</p>
      <h2>Was wir für Sie erledigen</h2>
      <p>Schwerpunkte sind Datenrettung und Display-Reparatur – dazu alles von der Windows-Installation bis zur Glasfaser- und WLAN-Einrichtung. Für Privatkunden, Schulen, Praxen, Kanzleien und Büros.</p>
    </div>
    <div class="cards">{cards}</div>
    <div class="business">
      <div class="business-icon">{icon('briefcase')}</div>
      <div>
        <h3>Für Unternehmen</h3>
        <p>Beratung zu Hard- und Software, Anschaffung, Installation und Betreuung. Reparaturen von Displays, Festplatten, Tastaturen, Druckern, Fax und Scannern, Router-Installation, Datensicherung, Datenrettung und Wasserschäden – sowie Software-Upgrades für Windows, Linux, macOS, Android, Office und Standardprogramme.</p>
      </div>
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="wrap intro-grid">
    <div>
      <p class="eyebrow">Sie suchen einen schnellen PC-Reparaturdienst in Hannover?</p>
      <h2>PC-Reparatur in Hannover</h2>
      <p>Ich führe ein IT-Unternehmen in Hannover und unterstütze Privatpersonen, Selbstständige und kleine Unternehmen bei allen Problemen rund um Computer, Laptop, Netzwerk und Software. System- und Hardwarefehler werden nach der Fehlerdiagnose noch vor Ort fachgerecht behoben, eine Windows-Installation ist in kurzer Zeit erledigt – ganz egal, ob es um die DSL-/WLAN-Router-Einrichtung in Ihrer Firma oder um Druckerprobleme bei Ihnen zuhause geht.</p>
      <p>Ob akute Störung oder langfristige Optimierung: Sie bekommen schnelle, zuverlässige und verständliche Unterstützung direkt vor Ort in Hannover oder per Fernwartung. Alle Aufträge werden nach vorheriger Terminvereinbarung und Dringlichkeit ausgeführt, und eine in Auftrag gegebene PC-Reparatur ist spätestens am folgenden Werktag erfolgreich abgeschlossen.</p>
    </div>
    <div class="split-cards">
      <div class="panel panel-warn">
        <h3>{icon('alert')} Typische Probleme</h3>
        <p class="muted">Viele Kunden kontaktieren uns wegen:</p>
        {ul(PROBLEMS, 'dots')}
      </div>
      <div class="panel panel-ok">
        <h3>{icon('check')} Unsere Lösung</h3>
        <p class="muted">Wir analysieren die Ursache und finden die passende Lösung:</p>
        {ul(SOLUTION, 'dots')}
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Warum Rat &amp; Tat</p>
      <h2>Warum Kunden aus Hannover uns wählen</h2>
    </div>
    <ul class="why">{''.join(f'<li>{icon("check")}<span>{e(w)}</span></li>' for w in WHY)}</ul>
  </div>
</section>

<section class="section section-alt">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Ablauf</p>
      <h2>So läuft die Unterstützung ab</h2>
    </div>
    <ol class="steps">{steps}</ol>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Kundenstimmen</p>
      <h2>Das sagen Kunden bei Google</h2>
    </div>
    <div class="reviews">{teasers}</div>
    <p class="center"><a class="btn btn-ghost" href="/bewertungen/">Alle Bewertungen lesen {icon('arrow')}</a></p>
  </div>
</section>

<section class="section section-alt">
  <div class="wrap narrow">
    <div class="section-head">
      <p class="eyebrow">FAQ</p>
      <h2>Häufige Fragen</h2>
    </div>
    <div class="faq">{faq}</div>
  </div>
</section>
"""
    return layout("/", "PC-Reparatur Hannover – schnelle Hilfe vom PC-Service | Rat & Tat EDV",
                  "Datenrettung, Display-Reparatur, PC- und Laptop-Reparatur in Hannover-List: vor Ort, in der Werkstatt oder per Fernwartung. Windows, Viren, Drucker, Glasfaser & WLAN. Tel. 0511 3400266.",
                  body, [business_ld(), faq_ld()])


def page_service(p):
    trail = [("/", "Start"), ("/leistungen/", "Leistungen"), (f"/{p['slug']}/", p["nav"])]
    lists = "".join(f'<div class="panel"><h2>{e(h)}</h2>{ul(items)}</div>' for h, items in p["sections"])
    texts = "".join(f'<div class="text-block"><h2>{e(h)}</h2><p>{e(t)}</p></div>' for h, t in p["text"])
    others = "".join(f'<a class="chip" href="/{o["slug"]}/">{icon(o["icon"])}{e(o["nav"])}</a>'
                     for o in SERVICE_PAGES if o is not p)
    body = f"""
<section class="page-hero">
  <div class="wrap">
    {crumbs(trail)}
    <div class="page-hero-row">
      <div class="page-hero-icon">{icon(p['icon'])}</div>
      <div>
        <h1>{e(p['h1'])}</h1>
        <p class="lead">{e(p['lead'])}</p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="tel:{S['phone_tel']}">{icon('phone')} {S['phone']}</a>
          <a class="btn btn-ghost" href="mailto:{S['email']}">{icon('mail')} E-Mail schreiben</a>
        </div>
      </div>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="svc-grid">{lists}</div>
    <div class="text-grid">{texts}
      <div class="text-block highlight"><h2>Vor Ort, Werkstatt oder Fernwartung</h2><p>Wir kommen zu Ihnen nach Hause oder ins Büro, Sie bringen Ihr Gerät in unsere Werkstatt in der {S['district']} ({e(S['street'])}) – oder wir helfen per Fernwartung. In der List und der Oststadt ohne Anfahrtskosten. Termine nach Vereinbarung, dringende Aufträge zuerst.</p></div>
    </div>
    <p class="cta-line">{icon('arrow')} {e(p['cta'])} <a href="tel:{S['phone_tel']}">{S['phone']}</a></p>
  </div>
</section>
<section class="section section-alt">
  <div class="wrap">
    <h2 class="small-head">Weitere Leistungen in Hannover</h2>
    <div class="quick quick-left">{others}<a class="chip" href="/leistungen/">{icon('tools')}Alle Leistungen</a></div>
  </div>
</section>
"""
    return layout(f"/{p['slug']}/", p["title"], p["desc"], body, [service_ld(p), breadcrumb_ld(trail)])


def page_leistungen():
    trail = [("/", "Start"), ("/leistungen/", "Leistungen")]
    groups = "".join(f'<div class="panel"><h2>{e(h)}</h2>{ul(items)}</div>' for h, items in PRICE_GROUPS)
    svc = "".join(f"""<a class="card card-link" href="/{p['slug']}/">
  <div class="card-icon">{icon(p['icon'])}</div><h3>{e(p['h1'])}</h3><p>{e(p['lead'])}</p>
  <span class="more">Mehr erfahren {icon('arrow')}</span></a>""" for p in SERVICE_PAGES)
    body = f"""
<section class="page-hero">
  <div class="wrap">
    {crumbs(trail)}
    <h1>Leistungen</h1>
    <p class="lead">PC- und Laptop-Reparatur, Einrichtung, Datensicherung und Service für Ihr Zuhause – in Hannover vor Ort, in der Werkstatt oder per Fernwartung.</p>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="cards">{svc}</div>
  </div>
</section>
<section class="section section-alt">
  <div class="wrap">
    <div class="section-head"><h2>Leistungsübersicht</h2></div>
    <div class="svc-grid svc-grid-3">{groups}
      <div class="panel panel-note"><h2>Anfahrt &amp; Preise</h2>
        <p><strong>Anfahrt:</strong> {e(ANFAHRT)}</p>
        <p>Alle Preise inkl. MwSt., exkl. Hardware/Software. Den Preis für Ersatzteile nennen wir Ihnen vorab.</p>
      </div>
    </div>
  </div>
</section>
"""
    return layout("/leistungen/", "Leistungen – PC-Service, Reparatur & Einrichtung in Hannover | Rat & Tat",
                  "Alle Leistungen von Rat & Tat EDV Service in Hannover: Installation, Hardware-Einbau, Datensicherung, Datenrettung, Reparatur, Smartphone, WLAN und Drucker.",
                  body, [breadcrumb_ld(trail)])


def page_bewertungen():
    trail = [("/", "Start"), ("/bewertungen/", "Bewertungen")]
    cards = "".join(review_card(n, w, t) for n, w, t in REVIEWS)
    body = f"""
<section class="page-hero">
  <div class="wrap">
    {crumbs(trail)}
    <h1>Kundenbewertungen</h1>
    <p class="lead">Was Kundinnen und Kunden aus Hannover über Rat &amp; Tat schreiben – alle Bewertungen stammen von Google.</p>
    <div class="hero-actions"><a class="btn btn-ghost" href="{GOOGLE_REVIEWS}" rel="noopener" target="_blank">Bewertungen bei Google ansehen {icon('arrow')}</a></div>
  </div>
</section>
<section class="section">
  <div class="wrap"><div class="reviews reviews-masonry">{cards}</div></div>
</section>
"""
    return layout("/bewertungen/", "Kundenbewertungen – Rat & Tat EDV Service Hannover",
                  "Erfahrungen von Kunden mit Rat & Tat EDV Service in Hannover-List: schnelle Hilfe, ehrliche Beratung, faire Preise. Alle Bewertungen von Google.",
                  body, [breadcrumb_ld(trail)])


def page_ueber():
    trail = [("/", "Start"), ("/ueber-mich/", "Über mich")]
    body = f"""
<section class="page-hero">
  <div class="wrap">
    {crumbs(trail)}
    <h1>Über mich</h1>
    <p class="lead">Ihr persönlicher IT-Service in Hannover.</p>
  </div>
</section>
<section class="section">
  <div class="wrap about-grid">
    <div class="about-text">
      <p class="big">Mein Name ist {e(S['owner'])} und ich unterstütze seit {S['years']}n Privatkunden, Selbstständige und kleine Unternehmen bei Computerproblemen, WLAN-Störungen, Druckereinrichtung, Datenrettung und allgemeinem IT-Support.</p>
      <p>Mein Ziel ist es, technische Probleme schnell, verständlich und zuverlässig zu lösen – ohne kompliziertes Fachchinesisch.</p>
      <h2>Mein Werdegang</h2>
      <p>Schon früh habe ich mich intensiv mit Computern, Netzwerken und Windows-Systemen beschäftigt. Im Laufe der Jahre habe ich zahlreiche Computer repariert, Netzwerke eingerichtet und Kunden bei technischen Problemen unterstützt. Als gelernter Fachinformatiker für Systemintegration biete ich Ihnen all meine Erfahrung an.</p>
      <p>Durch die tägliche Praxis kenne ich die typischen Herausforderungen vieler Anwender und kann Probleme häufig schnell identifizieren und beheben.</p>
      <h2>So arbeite ich</h2>
      <p>Mir ist wichtig, dass Kunden nachvollziehen können, was mit ihrer Technik passiert. Deshalb erhalten Sie:</p>
      {ul(['verständliche Erklärungen', 'transparente Empfehlungen', 'nachvollziehbare Lösungen', 'keine unnötigen Zusatzleistungen'])}
      <p class="quote">Ich suche immer die Lösung, die für den Kunden sinnvoll ist – nicht die teuerste.</p>
      <h2>Rat &amp; Tat in der Zeitung</h2>
      <figure class="press">
        <a href="/assets/zeitungsartikel.jpg" target="_blank" rel="noopener"><img src="/assets/zeitungsartikel.jpg" width="1280" height="596" alt="Zeitungsartikel „Ich mache alles, außer Fenster putzen“ über {e(S['owner'])} und Rat &amp; Tat in der List" loading="lazy"></a>
        <figcaption>„Ich mache alles, außer Fenster putzen“ – Zeitungsbericht über Rat &amp; Tat in der List. Zum Vergrößern antippen.</figcaption>
      </figure>
    </div>
    <aside class="about-side">
      <figure class="person">
        <img src="/assets/inhaber.jpg" width="772" height="446" alt="{e(S['owner'])} in seiner Werkstatt mit einer Grafikkarte" loading="lazy">
        <figcaption><strong>{e(S['owner'])}</strong> – Inhaber von Rat &amp; Tat</figcaption>
      </figure>
      <div class="panel">
        <h2>Warum Kunden mich beauftragen</h2>
        {ul(['Über 19 Jahre praktische IT-Erfahrung', 'Persönlicher Ansprechpartner', 'Vor-Ort-Service in Hannover und Umgebung', 'Unterstützung per Fernwartung möglich', 'Transparente Beratung und faire Preise', 'Hilfe für Privat- und Geschäftskunden'])}
      </div>
      <div class="panel">
        <h2>Meine Schwerpunkte</h2>
        {ul(['PC-Reparatur', 'Laptop-Reparatur', 'Windows-Installation', 'WLAN-Probleme beheben', 'Drucker einrichten', 'Virenentfernung', 'Datenrettung', 'Netzwerk- und Internetprobleme', 'Fernwartung und Soforthilfe'], 'dots')}
      </div>
      <div class="panel">
        <h2>Kunden aus Hannover vertrauen auf</h2>
        {ul(['Schnelle Hilfe bei akuten Problemen', 'Zuverlässige Fehlerdiagnose', 'Persönliche Betreuung', 'Langjährige Erfahrung', 'Einen lokalen Ansprechpartner'], 'dots')}
      </div>
    </aside>
  </div>
  <div class="wrap narrow center contact-teaser">
    <h2>Sie benötigen Unterstützung bei Computer, Laptop, WLAN oder Drucker?</h2>
    <p>Dann kontaktieren Sie mich gerne telefonisch oder per E-Mail. Ich helfe Ihnen vor Ort in Hannover oder per Fernwartung weiter – hier sind Sie richtig, wenn es um persönlichen, kundenfreundlichen Service geht.</p>
  </div>
</section>
"""
    return layout("/ueber-mich/", f"Über mich – {S['owner']}, IT-Service in Hannover | Rat & Tat",
                  f"{S['owner']} – seit über 19 Jahren persönlicher IT-Service für Privatkunden, Selbstständige und kleine Unternehmen in Hannover. Fachinformatiker Systemintegration.",
                  body, [breadcrumb_ld(trail)])


def page_kontakt():
    trail = [("/", "Start"), ("/kontakt/", "Kontakt")]
    body = f"""
<section class="page-hero">
  <div class="wrap">
    {crumbs(trail)}
    <h1>Kontakt &amp; Anfahrt</h1>
    <p class="lead">Rufen Sie an und vereinbaren Sie einen schnellen Termin.</p>
  </div>
</section>
<section class="section">
  <div class="wrap contact-grid">
    <div class="panel contact-panel">
      <h2>{e(S['name'])}</h2>
      <a class="contact-line" href="tel:{S['phone_tel']}">{icon('phone')}<span><small>Telefon</small>{S['phone']}</span></a>
      <a class="contact-line" href="tel:{S['mobile_tel']}">{icon('phone')}<span><small>Mobil</small>{S['mobile']}</span></a>
      <a class="contact-line" href="mailto:{S['email']}">{icon('mail')}<span><small>E-Mail</small>{S['email']}</span></a>
      <div class="contact-line">{icon('pin')}<span><small>Werkstatt</small>{e(S['street'])}<br>{S['zip']} {S['city']} ({S['district']})</span></div>
      <div class="contact-line contact-hours">{icon('clock')}<span><small>Öffnungszeiten</small>{hours_html()}</span></div>
      <p class="small muted">Vor-Ort-Termine nach Vereinbarung – dringende Aufträge zuerst.</p>
      <figure class="person">
        <img src="/assets/inhaber.jpg" width="772" height="446" alt="{e(S['owner'])} in seiner Werkstatt mit einer Grafikkarte" loading="lazy">
        <figcaption>Ihr Ansprechpartner: <strong>{e(S['owner'])}</strong></figcaption>
      </figure>
    </div>
    <div class="map-card">
      <div class="map-art" aria-hidden="true">
        <svg viewBox="0 0 400 260" preserveAspectRatio="xMidYMid slice"><defs><pattern id="g" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0v40" fill="none" stroke="currentColor" stroke-opacity=".12"/></pattern></defs><rect width="400" height="260" fill="url(#g)"/><path d="M-10 170 C80 150 140 190 220 160 S340 120 420 140" fill="none" stroke="currentColor" stroke-opacity=".25" stroke-width="10"/><path d="M150 -10 L190 280" fill="none" stroke="currentColor" stroke-opacity=".2" stroke-width="7"/><path d="M-10 70 L420 95" fill="none" stroke="currentColor" stroke-opacity=".15" stroke-width="5"/></svg>
        <div class="map-pin">{icon('pin')}</div>
      </div>
      <div class="map-body">
        <h2>Lageplan: So finden Sie uns</h2>
        <p>{e(S['street'])}, {S['zip']} {S['city']} – in der List.</p>
        <p class="small">{e(ANFAHRT)}</p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="{GOOGLE_MAPS}" target="_blank" rel="noopener">Route mit Google Maps</a>
          <a class="btn btn-ghost" href="{APPLE_MAPS}" target="_blank" rel="noopener">Apple Karten</a>
        </div>
        <p class="small muted">Die Karten öffnen sich beim Anbieter. Erst dann werden Daten an Google bzw. Apple übertragen.</p>
      </div>
    </div>
  </div>
</section>
"""
    return layout("/kontakt/", f"Kontakt & Anfahrt – Rat & Tat EDV Service, {S['street']} Hannover",
                  f"Rat & Tat EDV Service, {S['street']}, 30163 Hannover (List). Tel. 0511 3400266, mobil 0178 7142143, info@ratundtat-hannover.de. Termine nach Vereinbarung.",
                  body, [business_ld(), breadcrumb_ld(trail)])


def legal(path, h1, title, inner):
    trail = [("/", "Start"), (path, h1)]
    body = f"""
<section class="page-hero page-hero-slim"><div class="wrap">{crumbs(trail)}<h1>{e(h1)}</h1></div></section>
<section class="section"><div class="wrap narrow legal">{inner}</div></section>
"""
    return layout(path, title, f"{h1} von {S['name']}, {ADDR}.", body)


def page_impressum():
    inner = f"""
<h2>Angaben gemäß § 5 DDG</h2>
<p><strong>RAT &amp; TAT EDV SERVICE Hannover</strong><br>Inhaber: {e(S['owner'])}<br>{e(S['street'])}<br>{S['zip']} {S['city']}<br>Deutschland</p>
<h2>Kontakt</h2>
<p>Telefon: +49 (0)511 3400266<br>Mobil: +49 (0)178 7142143<br>E-Mail: <a href="mailto:{S['email']}">{S['email']}</a></p>
<h2>Haftung für Inhalte</h2>
<p>Die Inhalte dieser Seiten wurden mit größter Sorgfalt erstellt. Für die Richtigkeit, Vollständigkeit und Aktualität der Inhalte können wir jedoch keine Gewähr übernehmen. Alle Angebote sind freibleibend und unverbindlich. Wir behalten uns vor, Teile der Seiten oder das gesamte Angebot ohne gesonderte Ankündigung zu verändern, zu ergänzen oder zu löschen.</p>
<h2>Haftung für Links</h2>
<p>Unser Angebot enthält Links zu externen Websites Dritter, auf deren Inhalte wir keinen Einfluss haben. Für die Inhalte der verlinkten Seiten ist stets der jeweilige Anbieter oder Betreiber verantwortlich. Zum Zeitpunkt der Verlinkung waren keine rechtswidrigen Inhalte erkennbar. Bei Bekanntwerden von Rechtsverletzungen werden wir derartige Links umgehend entfernen.</p>
<h2>Urheber- und Kennzeichenrecht</h2>
<p>Die durch den Seitenbetreiber erstellten Inhalte und Werke auf diesen Seiten unterliegen dem deutschen Urheberrecht. Vervielfältigung, Bearbeitung, Verbreitung und jede Art der Verwertung außerhalb der Grenzen des Urheberrechts bedürfen der schriftlichen Zustimmung des Autors. Alle genannten und ggf. durch Dritte geschützten Marken- und Warenzeichen unterliegen den Bestimmungen des jeweils gültigen Kennzeichenrechts und den Besitzrechten der jeweiligen eingetragenen Eigentümer.</p>
<h2>Werbung</h2>
<p>Der Nutzung der im Impressum veröffentlichten Kontaktdaten zur Übersendung von nicht ausdrücklich angeforderter Werbung und Informationsmaterialien wird hiermit widersprochen.</p>
"""
    return legal("/impressum/", "Impressum", "Impressum – Rat & Tat EDV Service Hannover", inner)


def page_datenschutz():
    inner = f"""
<p class="muted">Stand: {date.today().strftime('%d.%m.%Y')}</p>
<h2>1. Verantwortlicher</h2>
<p>RAT &amp; TAT EDV SERVICE, {e(S['owner'])}, {e(S['street'])}, {S['zip']} {S['city']}<br>Telefon: {S['phone']} · E-Mail: <a href="mailto:{S['email']}">{S['email']}</a></p>
<h2>2. Das Wichtigste in Kürze</h2>
<p>Diese Website kommt ohne Cookies, ohne Tracking, ohne Analyse-Werkzeuge, ohne eingebettete Karten und ohne nachgeladene Schriften oder Skripte Dritter aus. Sie können sie besuchen, ohne Angaben über sich zu machen.</p>
<h2>3. Bereitstellung der Website</h2>
<p>Beim Aufruf der Website verarbeitet der Server technisch notwendige Daten, damit die Seiten ausgeliefert werden können: IP-Adresse, Datum und Uhrzeit, aufgerufene Seite, übertragene Datenmenge, Referrer sowie Browser und Betriebssystem. Rechtsgrundlage ist unser berechtigtes Interesse an einem sicheren und funktionsfähigen Webauftritt (Art. 6 Abs. 1 lit. f DSGVO). Wir selbst speichern keine Zugriffsprotokolle.</p>
<p>Die Website wird bei Cloudflare gehostet und über dessen Netzwerk ausgeliefert (Cloudflare Pages; Cloudflare, Inc., 101 Townsend St., San Francisco, CA 94107, USA). Cloudflare stellt die Seiten bereit und schützt die Website vor Angriffen. Dabei verarbeitet Cloudflare die oben genannten Verbindungsdaten in unserem Auftrag; mit Cloudflare besteht ein Vertrag zur Auftragsverarbeitung. Cloudflare ist unter dem EU-US Data Privacy Framework zertifiziert, das ein angemessenes Datenschutzniveau für Übermittlungen in die USA sicherstellt (Art. 45 DSGVO). Weitere Informationen: <a href="https://www.cloudflare.com/de-de/privacypolicy/" rel="noopener">cloudflare.com/privacypolicy</a>.</p>
<h2>4. Kontakt per Telefon oder E-Mail</h2>
<p>Wenn Sie uns anrufen oder schreiben, verarbeiten wir Ihre Angaben (z. B. Name, Telefonnummer, E-Mail-Adresse, Ihr Anliegen), um Ihre Anfrage zu beantworten und gegebenenfalls einen Auftrag durchzuführen. Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DSGVO (Anbahnung und Durchführung eines Vertrags) bzw. lit. f DSGVO für allgemeine Anfragen. Wir löschen die Daten, sobald sie nicht mehr erforderlich sind, es sei denn, gesetzliche Aufbewahrungspflichten (z. B. für Rechnungen) stehen dem entgegen.</p>
<h2>5. Links zu Google Maps, Apple Karten und Google-Bewertungen</h2>
<p>Auf der Kontaktseite und bei den Bewertungen verlinken wir auf Google Maps, Apple Karten und unser Google-Profil. Erst wenn Sie einen solchen Link anklicken, verlassen Sie unsere Website, und es gelten die Datenschutzbestimmungen des jeweiligen Anbieters (Google Ireland Limited bzw. Apple Distribution International Ltd.).</p>
<h2>6. Ihre Rechte</h2>
<p>Sie haben das Recht auf Auskunft (Art. 15 DSGVO), Berichtigung (Art. 16), Löschung (Art. 17), Einschränkung der Verarbeitung (Art. 18), Datenübertragbarkeit (Art. 20) und Widerspruch gegen Verarbeitungen auf Grundlage berechtigter Interessen (Art. 21). Eine erteilte Einwilligung können Sie jederzeit mit Wirkung für die Zukunft widerrufen. Eine formlose Nachricht an die oben genannten Kontaktdaten genügt.</p>
<p>Sie können sich außerdem bei einer Datenschutz-Aufsichtsbehörde beschweren, für uns zuständig ist: Die Landesbeauftragte für den Datenschutz Niedersachsen, Prinzenstraße 5, 30159 Hannover, <a href="https://www.lfd.niedersachsen.de" rel="noopener">lfd.niedersachsen.de</a>.</p>
<h2>7. Verschlüsselung</h2>
<p>Die Website wird ausschließlich über eine verschlüsselte Verbindung (HTTPS/TLS) ausgeliefert.</p>
"""
    return legal("/datenschutz/", "Datenschutzerklärung", "Datenschutzerklärung – Rat & Tat EDV Service Hannover", inner)


def page_404():
    body = f"""
<section class="page-hero"><div class="wrap narrow center">
  <h1>Seite nicht gefunden</h1>
  <p class="lead">Diese Seite gibt es nicht (mehr). Vielleicht hilft Ihnen eine dieser Seiten weiter:</p>
  <div class="quick">{''.join(f'<a class="chip" href="/{p["slug"]}/">{icon(p["icon"])}{e(p["nav"])}</a>' for p in SERVICE_PAGES)}</div>
  <p><a class="btn btn-primary" href="/">Zur Startseite</a></p>
</div></section>"""
    return layout("/404.html", "Seite nicht gefunden | Rat & Tat EDV Service", "Seite nicht gefunden.", body)


# ---------------------------------------------------------------- llms.txt (Kurzinfo für KI-Assistenten)
def llms_txt():
    u = S["base_url"]
    svc = "\n".join(f"- [{p['h1']}]({u}/{p['slug']}/): {p['lead']}" for p in SERVICE_PAGES)
    hours = "; ".join(f"{d}: {t}" for d, t in HOURS)
    faq = "\n".join(f"- **{q}** {a}" for q, a in FAQ)
    return f"""# {S['name']}

> IT-Service und Computer-Reparatur in Hannover-{S['district']}: Datenrettung, Display-Reparatur, PC- und Laptop-Reparatur, Virenentfernung, Windows-Installation, Drucker-, Glasfaser- und WLAN-Einrichtung. Für Privatkunden, Selbstständige und kleine Unternehmen – in der Werkstatt, vor Ort in Hannover und Umgebung oder per Fernwartung. Inhaber {S['owner']}, {S['years']} Erfahrung, 4,8 von 5 Sternen bei über 130 Google-Bewertungen.

## Kontakt

- Adresse: {ADDR} (Stadtteil {S['district']})
- Telefon: {S['phone']} · Mobil: {S['mobile']}
- E-Mail: {S['email']}
- Öffnungszeiten: {hours}
- Anfahrt: {ANFAHRT}
- Website: {u}/

## Leistungen

{svc}
- [Alle Leistungen]({u}/leistungen/)

## Häufige Fragen

{faq}

## Weitere Seiten

- [Kundenbewertungen]({u}/bewertungen/)
- [Über mich]({u}/ueber-mich/)
- [Kontakt & Anfahrt]({u}/kontakt/)
- [Impressum]({u}/impressum/)
"""


# ---------------------------------------------------------------- Build
def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(os.path.join(OUT, "assets"))
    shutil.copytree(os.path.join(ROOT, "static"), OUT, dirs_exist_ok=True)
    css = open(os.path.join(ROOT, "style.css"), encoding="utf-8").read()
    open(os.path.join(OUT, "assets", "style.css"), "w", encoding="utf-8").write(css)
    v = hashlib.sha256(css.encode()).hexdigest()[:10]

    pages = {
        "/": page_home, "/leistungen/": page_leistungen, "/bewertungen/": page_bewertungen,
        "/ueber-mich/": page_ueber, "/kontakt/": page_kontakt, "/impressum/": page_impressum,
        "/datenschutz/": page_datenschutz,
    }
    for p in SERVICE_PAGES:
        pages[f"/{p['slug']}/"] = (lambda p=p: page_service(p))

    global layout
    base_layout = layout

    def versioned(*a, **k):
        k["css_v"] = v
        return base_layout(*a, **k)
    layout = versioned

    for path, fn in pages.items():
        d = os.path.join(OUT, path.strip("/"))
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(fn())
    open(os.path.join(OUT, "404.html"), "w", encoding="utf-8").write(page_404())

    today = date.today().isoformat()
    prio = {"/": "1.0", "/kontakt/": "0.8", "/leistungen/": "0.8"}
    urls = "".join(
        f"  <url>\n    <loc>{S['base_url']}{p}</loc>\n    <lastmod>{today}</lastmod>\n    <priority>{prio.get(p, '0.7' if 'hannover' in p else '0.5')}</priority>\n  </url>\n"
        for p in pages)
    open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8").write(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    # Cloudflare Pages: Kopfzeilen und Weiterleitungen
    headers = """/*
  Content-Security-Policy: default-src 'self'; img-src 'self' data:; object-src 'none'; base-uri 'self'; frame-ancestors 'none'
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=()

/assets/*
  Cache-Control: public, max-age=604800

/sitemap.xml
  ! Content-Security-Policy

# Vorschau-Adressen nicht in Suchmaschinen
https://:project.pages.dev/*
  X-Robots-Tag: noindex
"""
    redirects = """/start / 301
/start/ / 301
/kundenbewertungen /bewertungen/ 301
/kundenbewertungen/ /bewertungen/ 301
/kundenbewertungen_1 /bewertungen/ 301
/wlan-probleme-in-hannover /wlan-probleme-hannover/ 301
/wlan-probleme-in-hannover/ /wlan-probleme-hannover/ 301
/%C3%BCber-mich /ueber-mich/ 301
"""
    open(os.path.join(OUT, "_headers"), "w", encoding="utf-8").write(headers)
    open(os.path.join(OUT, "_redirects"), "w", encoding="utf-8").write(redirects)
    # Suchmaschinen und KI-Assistenten (ChatGPT, Claude, Perplexity, Gemini …) ausdrücklich erlauben
    bots = ["*", "Googlebot", "Bingbot", "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot",
            "Claude-User", "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot", "Applebot-Extended"]
    open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8").write(
        "".join(f"User-agent: {u}\n" for u in bots) + f"Allow: /\n\nSitemap: {S['base_url']}/sitemap.xml\n")
    open(os.path.join(OUT, "llms.txt"), "w", encoding="utf-8").write(llms_txt())
    open(os.path.join(OUT, f"{INDEXNOW_KEY}.txt"), "w", encoding="utf-8").write(INDEXNOW_KEY)
    print(f"{len(pages) + 1} Seiten nach {OUT} geschrieben (CSS v={v})")


if __name__ == "__main__":
    main()
