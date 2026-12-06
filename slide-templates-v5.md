# Gallery v5 — Explainer (standalone HTML, cream poster)

Illustration-led stage deck for **talks, keynotes, teaching and recap events** where the audience must *understand* concepts, not just feel a mood. Like v4 it is **not** a madebytle.com page: `src/*.html` partials are built into one self-contained `index.html` + `deck.css` inside the project (fonts and art bundled, works offline on the venue laptop).

Reference deck (Tle loved the first part, slides ~1–45): `162 AI Recap 2026/deck/` — NDA talk, 7 Dec 2569, 171 slides after the final polish pass (Dec 2026).

Starter kit: [`templates/v5-explainer/`](./templates/v5-explainer/) — copy the whole folder into the project (`deck/`). `src/10-patterns.html` holds one slide per pattern; `README.md` in the kit lists the commands.

## When to pick v5

| Pick v5 Explainer | Pick v4 Cinematic | Pick v1–v3 |
|---|---|---|
| Concepts to explain (how X works, what changed, lessons) | Product launch / proposal with real app screens | Fine to publish on madebytle.com |
| Long talk (1–4 h, 40–170 slides), news + lessons zones | 20–30 slides, two speakers, photo series | Shared as a link |
| Light, friendly, poster look | Dark cinematic photos | — |

## The look (what made Tle say yes)

1. **Light cream poster theme, one palette everywhere**: bg `#FBF5EE`, ink `#1D1611`, accent orange `#F26B38` / `#E2501C`, soft `#FCD9C8`. IBM Plex Sans Thai bundled as woff2. Pixel-square motif top-right (`--pix`, swap for a client motif).
2. **One flat-vector explainer illustration per slide** (`.slide.viz`). The picture *explains* the mechanism (a loop, a pipeline, three doors, a bot's anatomy) — not a mood photo. Art sits right-bottom at `background-size:auto 84%`; the left 420–470px pane holds: kick + `h1.m` with **one** `.hl` + one-line lead + ≤3 chips. Everything else moves to the speaker note.
3. **Fewer words.** If a slide needs a paragraph, the paragraph goes in `<aside class="note">`.
4. **Accent can switch per chapter**: `style="--accent:#…"` on the `<section>` (`.hl`, `.kick`, chrome dash, tile dates follow). Stay inside the warm palette.
5. **Evidence tags on facts** (`.tg`): `f` ยืนยัน · `c` บริษัทอ้าง · `p` ข่าว · `r` รอตรวจ / ยังไม่ออก · `e` ประสบการณ์ / ไอเดียใช้งาน · `h` คำนวณเอง (our own arithmetic — never `r`). The tag must agree with the sentence next to it ("บริษัทอ้าง" text ⇒ `c`, not `f`); pick one vocabulary (Thai) for the whole deck.

## Image style block (`/kiki-gpt` prompt template)

Send as one series; generate 1 first, check it, then queue the rest with "match the style of <first path>".

```
Flat vector EXPLAINER illustration for a presentation slide, 16:9, 1672x941.
Subject: <the mechanism to explain, e.g. "an AI agent loop: plan → act → check → repeat, drawn as a circular track with 4 stations">.
Style: clean flat vector, thick even #1D1611 outlines, rounded shapes, no gradients, no shadows, generous whitespace.
Palette ONLY: #1D1611 outline, #F26B38 and #E2501C orange, #FCD9C8 soft peach, #CFC6BC warm grey, #FFFFFF white, on a flat cream #FBF5EE background (background baked in, edge to edge).
Characters: AI agents are small orange one-eyed capsule robots; people are simple faceless figures (no real people, no recognisable faces).
Composition: all art in the RIGHT 58% of the frame; the LEFT 42% is empty cream for the headline.
NO text, NO letters, NO numbers, NO logos anywhere in the image.
```

Name files `img/vNN-short-name.png` (NN = slide order). Never generate faces of real people (speakers, clients). Divider photos (`.slide.photo`) may be mood photos — people seen from behind, same warm cream grade.

## Patterns (all in `src/10-patterns.html`)

| # | Pattern | Key classes | Use |
|---|---|---|---|
| P1 | Cover | `.slide.photo[data-bare]` + `.scrim l`, `h1.xl`, `.who .pill` | first slide, chrome inline |
| P2 | **Viz** (main) | `.slide.viz` + `.bg` + `.pane` (420–470px), `h1.m`, `.hl`, `.lead.s`, `.chips .chip(.o)` | ≥ 60% of slides |
| P3 | Photo divider | `.slide.photo` + `.scrim l` + `.div-no` (outlined chapter number) + `.kick.en` | chapter start |
| P4 | Quote | `.qt blockquote(.th)` + `cite` | one question for the room |
| P5 | Bento per topic | `.bento-slide .bento-wrap .bento-head(.logos) .bento .bt(.hero/.ink/.soft) .c2 .r2 .tg` | 6×3 grid, hero c2 r2, 8 tiles, every tile tagged — generate with `tools/bento.py` |
| P6 | News | `.news .meta .date .facts` + `.side .arch .box(.o/.ink/.dash) .ar` | one news story + diagram |
| P7 | Press (newspaper) | `.press .mast .body .story .sec .cat .dek .stats` + `.side figure figcaption .clips .clip` | real news photo **with credit** |
| P7b | Press bar chart | `.press .drops .r i b` | bar width = value / max |
| P8 | Headline wall | `.wall .clip(.big/.o) .o .h .t` | real headlines, 4 cols |
| P9 | Demo (only dark slide) | `.slide.demo` + `{{ctd:}}`, `.live`, `.steps-d`, `.watch` | live demo + fallback line |
| P10 | Lesson viz | `.slide.viz.lesson-viz` + `.lno` + `.sr` (แผล) + `.sr.rule` (กฎ) | scar → rule, with own illustration |
| P11 | Sticky-note wall | `.slide.lesson` + `h1.notes-h` + `.notes .n i small` | 8 rules summary |
| P12 | Text cards (sparingly) | `.wrap .grid.g3 .card(.o/.ink)`, `.tl`, `.flow`, `.chk`, `.tbl` | ≤ 1 in 5 slides |
| P13 | **Logo wall** | `.slide.grp.aw .gwrap .ghead .bands .band(.lab) .bl .tiles .t .lgo` | a whole market on one slide (e.g. 48 agents) — name + icon tiles banded by category, 7 per row |
| P14 | **Connector grid** | `.grp.cx .body .nums .n1(.o) .groups .g h3 .it .c(.top) .lgo` | 3 tagged numbers + 6 category groups; `.top` ring = most used |
| P15 | **Cross-app flow** | `.grp.xf(.hero) .flows .row .who .chain .st .lgo .sn .sd .ar .out` + `.strip` | "one sentence → app → app → app → outcome"; hero = one big chain, plain = 3 rows (1 real case tagged `c`, ideas tagged `e`) |
| P16 | **Profile / people** | `.slide.prof .ph(.mono) .id .main .tlv(.now) .stats .stat`; `.grp.lg/.map/.rel .cards .pc .top .av .hk .dt .foot` | one person per slide + group cards; real avatars from public profiles, `.mono` monogram when no suitable photo |
| P17 | Bar ranking | `.stars .row(.old) .who span .bar i .v` | GitHub stars, prices… width = value / max, grey = baseline |
| P18 | **Viz + callouts** | `.slide.viz` + `.callout` / `.callout.bub` (absolute, px) | label parts of a text-free illustration (anatomy, pipeline) with HTML pills |
| — | Press add-ons | `.press .tline .r(.hot)`, `.press .legal > div(.ok/.no) .y .t .d` | dated saga timeline, court/legal verdict cards |
| — | Bento number | `.bt .vno` | big outlined version/step number to fill a tile that would look empty |

Chrome shortcodes (expanded by `build.py`): `{{ct:Chapter label}}` top bar (logo + `BRAND_NAME`), `{{ctd:…}}` same on dark slides, `{{cb}}` / `{{cb:source line}}` bottom bar + page number. Brand/logo/footer are constants at the top of `build.py`; `img/logo.png` is a placeholder.

## Generators (`tools/`)

- `vizify.py` — `SPECS` list `(file, data-title, mode, img, kick, h1, lead, chips)`. `replace` turns a text slide into a viz slide and **moves the old on-slide text into the note**; `before` inserts a viz breather. Skips specs whose image isn't generated yet → write text slides first, run again as images land.
- `bento.py` — `DATA` list → bento slides between `<!-- BENTO:START -->` / `<!-- BENTO:END -->` in `TARGET`. Optional vendor SVGs in `img/logos/` via `HEAD_LOGOS` / `TILE_LOGOS`.
- `shot.sh` — screenshot **one** slide in ~2 s (own Chrome profile per call, so `xargs -P 8` works). Use it for fix → look → fix; run `build_pdf.py` only at the end.
- The reference deck also has zone generators from a data list — copy their pattern when a zone has ≥ 5 similar slides or a list that will change: `lessons.py`, `mint.py`, `people.py` (profiles + group cards from a PEOPLE list), `agents.py` (logo wall + connector grid + flows from `agents.json` / `connectors.json`, with a `SHORT` name map and a `TOP` set), `mcpapps.py`. All are marker-based (`<!-- NAME:START -->…<!-- NAME:END -->`) and idempotent: **edit the generator, never the generated HTML**.
- Logos for P13–P15: square app icons in `img/logos/<slug>.png` (or `img/agents/`, `img/connectors/`), from official sites / registries — not drawn by `/kiki-gpt`.

## Build order

1. Outline: chapters → one message per slide → which fact (with source in `docs/research/`) proves it. Tle OKs.
2. Write text slides in `src/NN-chapter.html` from the starter patterns (every slide: `data-title`, `data-time`, `data-who`, `aside.note`).
3. Image list → `/kiki-gpt` with the style block (first one, check, queue the rest). **Every zone gets its own illustrations.**
4. As images land: `tools/vizify.py` → `build.py`.
5. `build_md.py` → `deck.md` (head = evidence register in `deck-head.md`, tail = Q&A in `deck-qa.md`).
6. `build_pdf.py` → `qa/deck.pdf` + `qa/s-NN.png` → contact sheet → zoom check → fix → repeat.

## QA

- `python3 build_pdf.py` screenshots each slide (`index.html?shot#n`) with headless Chrome and joins with `img2pdf`. **Never `--print-to-pdf` / `window.print()`** (see v4). Check in Quick Look: `qlmanage -t -s 1600 -o /tmp qa/deck.pdf`.
- Contact sheet: paste `qa/s-*.png` into a 4-column grid (PIL) and look at the whole deck at once — spot text-only runs, theme breaks, repeated layouts.
- Zoom every slide with a `.hl` strip at full size: Thai upper vowels must not touch the strip on the next line.
- Viz slides: text pane must not overlap the art; if it does, narrow the pane or ask for art further right.
- Viewer keys: `←/→` · `F` fullscreen · `N` notes · `G` grid · `#n` deep link.

### Final polish pass (before the event)

1. Render every slide with `tools/shot.sh` in parallel → full-size PNGs.
2. Review in chunks of ~30 slides (ask Tle before fanning out parallel reviewer agents — it costs many tokens). Each finding: slide, problem, severity (high = wrong fact / unreadable / broken layout).
3. Fix **deck-wide CSS first** (one rule fixes dozens of slides), then individual slides. Re-render only touched slides.
4. Re-check the slides you changed at full size; a global CSS rule moves line breaks on *every* slide — flip through the whole PDF once more.
5. Verify any "fix" with pixels, not belief (the multiply-blend fix made things worse — see rules).

## Rules learned (Tle's verdicts on the reference deck)

- **Fewer words, pictures that explain.** Mood photos only on dividers.
- **Every zone stays in the same cream/orange theme.** Tle rejected a green Discord-style zone and a dark lessons zone as "หลุดธีม". Variety comes from layout (bento, press, wall, notes), not from a new palette.
- **Every zone needs its own explainer illustrations.** Text-only later zones were called "ขี้เกียจสร้างภาพประกอบ". Budget image generation for the whole deck, not just the opening.
- Thai headline `line-height ≥ 1.6`; no wide letter-spacing on Thai (wide tracking only on Latin `.kick.en`).
- Evidence tag on every fact; numbers only from `docs/research/` — never invented. Company claims are said as "เขาบอกว่า".
- Never generate real people's faces; no text inside generated images (spelling breaks).
- Templates evolve, decks freeze — don't edit this kit while building a deck.

Added after the final polish (Dec 2026, 171 slides):
- **No "deck talking to itself" on slides (Tle: "สไลด์ slop").** Never put on a slide: disclaimers about the speaker ("มุมมองของผู้บรรยาย", "กรอบของผู้บรรยาย", "— สมมติฐาน"), structure labels ("เปิดเรื่อง", "Core Narrative", "Key message ของทั้งวัน", "Key message · กระบวนท่า N", "Checkpoint Question"), stage narration ("เริ่มจาก… แล้วค่อย…", "ถ้ากลับบ้านไปแล้ว… = คุ้มแล้ว"), or fact-check report labels ("verified", "company claim", "release: verified"). Hedges and "how I'll tell this" go in the speaker note; chrome labels name the *content* ("ปี 2026 ของผม", "Chatbot → AI Workforce"); evidence tags use the deck's short Thai vocabulary (ยืนยัน / บริษัทอ้าง / รอตรวจ). Grep the visible text for these before every QA pass.
- **Market / ecosystem slides = name + icon.** Tle asked for "ต้องมีชื่อกับ icon" and rejected a borrowed screenshot as off-theme: rebuild the list in our tiles (P13/P14), real logos, short names that never truncate.
- **Show combinations, not catalogues.** A connector list alone is flat; the slide that lands is the cross-app chain (P15) — "Calendar → Gmail → Notion → draft". One real case (company claim) + ideas clearly tagged "ไอเดียใช้งาน".
- **Labels live in HTML, not in the art.** Anatomy-style illustrations get `.callout` pills; a slide of unlabeled dots was the #1 QA finding.
- **No empty placeholders on stage.** Dashed "โลโก้" boxes for sponsors that never came → replace with the organiser logo or cut the row. Empty bento tiles → `.vno` big number or a real stat.
- **Chrome on photo/illustrated slides needs a cream pill** (label + page number), otherwise unreadable on busy art.
- **`text-wrap: pretty` + `balance`** removes most Thai orphan words deck-wide; still add `&nbsp;` inside dates ("1&nbsp;พ.ย.") and names, and `<br>` in short headlines where the break matters.
- **Never `mix-blend-mode: multiply` on the illustration.** Art baked on cream × cream paper = a visibly darker box (it was added in polish, measured, and reverted). If art and paper differ, regenerate or recolour the art background.
- **Find-and-replace across `src/` hits `data-title` and notes too.** Scope replacements to the exact slide line; re-diff after.
- Timelines/charts: one row = one period ("มี.ค.–เม.ย."), axis labels say what the bar is ("ราคา ~$238", not a bare number); don't plot a mixed-unit value as a bar — put it in a caption.
