# Sundar

A skin analysis prototype: three selfies and a short quiz produce a skin report, possible conditions worth checking with a dermatologist, and a morning and night routine with products for the user's country.

Cosmetic guidance only, not a medical diagnosis.

## Layout
- `app/template.html` – the app (HTML, CSS, JS). Edit this.
- `app/build.py` – embeds the knowledge base into the template and writes `app/index.html`.
- `app/index.html` – built, self-contained page. Open it in a browser.
- `knowledge/` – concerns, routine rules, conditions, and per-country product lists (`products/US.json`, `products/IN.json`). See `knowledge/README.md`.

## Build
```
python3 app/build.py
```

## Notes
- Photo analysis uses the Claude artifact `sample` capability, so it runs inside Claude. Hosted on its own site, it will need an API backend and can then use a live camera view.
- Prices are approximate; a dermatologist should review the rules before launch.
