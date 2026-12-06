# v5 Explainer — starter kit

Copy this whole folder into the project (e.g. `<project>/deck/`), then:

```bash
python3 tools/bento.py     # optional: regenerate bento slides from DATA
python3 tools/vizify.py    # optional: turn text slides into viz slides from SPECS
python3 build.py           # src/*.html → index.html   (edit BRAND_NAME / LOGO / FOOTER at the top first)
python3 build_md.py        # index.html → deck.md (speaker brief; edit deck-head.md / deck-qa.md)
python3 build_pdf.py       # per-slide headless-Chrome screenshots → qa/deck.pdf + qa/s-NN.png
open index.html            # ←/→ · F fullscreen · N notes · G grid · #n deep link
sh tools/shot.sh 12 /tmp/shots "$PWD"   # one slide → /tmp/shots/s-012.png (parallel-safe)
```

- `src/10-patterns.html` is a gallery (one slide per pattern). Copy the slides you need into chapter files (`10-…`, `20-…`), then delete it. Point `TARGET` in `tools/bento.py` and the file names in `tools/vizify.py` SPECS at your chapter files.
- **Images are placeholders.** `img/v-example.png`, `img/v-example-2.png` (explainer art) and `img/photo-example.png` (divider photo) are copied from the AI Recap 2026 deck so the starter renders. `img/news/example.jpg` is intentionally missing (the press figure shows grey). `img/logo.png` / `img/logo-light.png` are generated placeholders — replace with the client logo. Generate the real art with `/kiki-gpt` (prompt template in `../../slide-templates-v5.md`).
- Patterns P13–P18 (logo wall, connector grid, cross-app flows, profile / people cards, bar ranking, viz callouts) use empty `.lgo` / `.mono` placeholders — put real square logos in `img/logos/` and set `style="background-image:url(img/logos/<slug>.png)"`.
- Spec: `../../slide-templates-v5.md`. Reference deck: `Vibe Docs/162 AI Recap 2026/deck/`.
