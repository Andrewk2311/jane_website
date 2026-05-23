# Jane Kenny — Portfolio

Static portfolio site for sports journalist Jane Kenny.

## Local preview

```bash
python3 -m http.server 8080
```

Open http://localhost:8080

## Updating writing samples

```bash
python3 scripts/fetch-articles.py
```

Edit the `CURATED` list in `scripts/fetch-articles.py` to change which stories appear. Podcast appearances are in `data/podcasts.json`.

## GitHub Pages

This repo can be published with **Settings → Pages → Deploy from branch → `main` / root**.
