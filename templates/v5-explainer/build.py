#!/usr/bin/env python3
"""Assemble index.html from src/*.html partials (sorted by name) and expand chrome shortcodes.

{{ct:Label}}   top chrome: brand logo + deck name on the left, chapter label on the right
{{ctd:Label}}  same on dark slides (.slide.demo) — uses the light logo
{{cb}} / {{cb:source text}}  bottom chrome: source / footer line + page number

Edit the constants below once per deck. Never hand-edit index.html.
"""
import re, pathlib

BRAND_NAME = "Deck name 2026"          # text next to the logo in the top chrome
LOGO = "logo.png"                      # img/<LOGO> on cream slides (placeholder — replace with the client logo)
LOGO_DARK_BG = "logo-light.png"        # img/<LOGO_DARK_BG> on dark (demo) slides
LOGO_ALT = "Brand"
FOOTER = "event.example.com · Organiser name"   # default bottom line when {{cb}} has no source

here = pathlib.Path(__file__).resolve().parent
parts = sorted((here / "src").glob("*.html"))
html = "".join(p.read_text() for p in parts)

def ct(label, logo):
    return (f'<div class="ct"><span class="brand"><img src="img/{logo}" alt="{LOGO_ALT}">'
            f'<span>{BRAND_NAME}</span></span><span class="ch">{label}</span></div>')

html = re.sub(r"\{\{ct:(.*?)\}\}", lambda m: ct(m.group(1), LOGO), html)
html = re.sub(r"\{\{ctd:(.*?)\}\}", lambda m: ct(m.group(1), LOGO_DARK_BG), html)
html = re.sub(r"\{\{cb(?::(.*?))?\}\}",
              lambda m: f'<div class="cb"><span class="src">{m.group(1) or FOOTER}</span><span class="pg"></span></div>', html)
(here / "index.html").write_text(html)
print("index.html:", len(re.findall(r'<section class="slide', html)), "slides")
