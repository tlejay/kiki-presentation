#!/usr/bin/env python3
"""Turn text-heavy slides into illustration-led 'viz' slides (the v5 Explainer main pattern).

Workflow: write the deck as text slides first → generate one explainer image per slide via /kiki-gpt
(img/vNN-name.png) → list them in SPECS → `python3 tools/vizify.py` → `python3 build.py`.

mode "replace": the slide with that data-title becomes a viz slide. Its old on-slide detail is NOT lost:
                it is stripped to plain text and appended to the speaker note.
mode "before":  a new viz slide is inserted before that slide (a visual breather / intro).
Idempotent: slides already marked "viz" are skipped; specs whose image does not exist yet are skipped.
"""
import html, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC, IMG = ROOT / "src", ROOT / "img"

SPECS = [
  # (file, data-title, mode, img (no .png), kick, h1_html (ONE .hl), lead (one line), chips (≤3, first = orange))
  ("10-patterns.html", "Key message", "before", "v-example", "หัวข้อ · ชื่อแนวคิด",
   'ประโยคเดียว<br><span class="hl">ที่ภาพอธิบาย</span>', "lead หนึ่งบรรทัด", ["คำสำคัญ 1", "คำสำคัญ 2"]),
]

def find_section(s, title):
    return re.search(r'<section class="([^"]*)" data-title="%s"([^>]*)>(.*?)</section>\n?' % re.escape(title), s, re.S)

def plain(fragment):
    t = re.sub(r'<(br|/li|/div|/p|/h\d|/tr|/td|/th|/span)[^>]*>', ' · ', fragment)
    t = html.unescape(re.sub(r'<[^>]+>', '', t))
    t = re.sub(r'\s+', ' ', t)
    return re.sub(r'(\s*·\s*)+', ' · ', t).strip(' ·')

def build(attrs, img, ct, kick, h1, lead, chips, cb, note):
    chips_html = ""
    if chips:
        chips_html = '\n    <div class="chips" style="margin-top:22px">' + "".join(
            f'<span class="chip{" o" if i == 0 else ""}">{c}</span>' for i, c in enumerate(chips)) + "</div>"
    lead_html = f'\n    <p class="lead s" style="margin-top:18px">{lead}</p>' if lead else ""
    return (f'<section class="slide viz"{attrs}>\n'
            f'  <div class="bg" style="background-image:url(img/{img}.png)"></div>\n'
            f'  {ct}\n'
            f'  <div class="pane" style="width:420px">\n'
            f'    <div class="kick">{kick}</div>\n'
            f'    <h1 class="m">{h1}</h1>{lead_html}{chips_html}\n'
            f'  </div>\n'
            f'  {cb}\n'
            f'  <aside class="note">{note}</aside>\n'
            f'</section>\n')

for fn, title, mode, img, kick, h1, lead, chips in SPECS:
    if not (IMG / f"{img}.png").exists():
        print("skip (no image yet)", title); continue
    p = SRC / fn; s = p.read_text()
    m = find_section(s, title)
    if not m: print("not found:", title); continue
    cls, attrs, body = m.group(1), m.group(2), m.group(3)
    ctm = re.search(r'\{\{ct[^}]*\}\}', body)
    ct = ctm.group(0) if ctm else "{{ct:}}"
    if mode == "before":
        if f'data-title="Visual · {kick}"' in s: continue
        new = build(f' data-title="Visual · {kick}" data-time="0:45" data-who="Speaker"', img, ct, kick, h1, lead, chips,
                    "{{cb}}", "ภาพพักสายตา — เล่าภาพก่อน แล้วค่อยเปิดรายละเอียดหน้าถัดไป")
        s = s[:m.start()] + new + "\n" + s[m.start():]
    else:
        if "viz" in cls.split(): continue
        cbm = re.search(r'\{\{cb[^}]*\}\}', body)
        cb = cbm.group(0) if cbm else "{{cb}}"
        note_m = re.search(r'<aside class="note">(.*?)</aside>', body, re.S)
        note = note_m.group(1).strip() if note_m else ""
        detail = plain(re.sub(r'<aside class="note">.*?</aside>|\{\{[^}]*\}\}', '', body, flags=re.S))
        note = f"{note}\n[รายละเอียดที่ย้ายออกจากสไลด์] {detail}"
        new = build(f' data-title="{title}"{attrs}', img, ct, kick, h1, lead, chips, cb, note)
        s = s[:m.start()] + new + "\n" + s[m.end():]
    p.write_text(s)
    print("ok", title)
