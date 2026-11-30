# Rat & Tat EDV Service – Website

Statische Website für https://www.ratundtat-hannover.de (Inhaber Shahriar Kordian, Hannover-List).

- `content.py` – alle Inhalte (Adresse, Telefon, Leistungen, FAQ, Bewertungen)
- `build.py` – erzeugt die Seiten nach `site/` (`python build.py`), inkl. Sitemap, robots.txt, `_headers` und `_redirects` für Cloudflare Pages
- `style.css` – Gestaltung (keine externen Schriften oder Skripte)
- `static/` – Logo, Favicon, Icons

## Hosting

Cloudflare Pages, Projekt `ratundtat-hannover` im Cloudflare-Konto des Inhabers (Direct Upload, kein Git-Build).
Domain: `www.ratundtat-hannover.de` per CNAME bei IONOS auf `ratundtat-hannover.pages.dev`;
die Domain ohne www leitet bei IONOS auf www weiter. E-Mail (MX/SPF) bleibt bei IONOS.

## Bewertungen

Die Google-Bewertungen in `content.py` sind eine manuelle Übernahme (Stand 30.11.2026), Namen gekürzt, Datum auf Monat gerundet.
Neue Bewertungen werden nicht automatisch übernommen.
