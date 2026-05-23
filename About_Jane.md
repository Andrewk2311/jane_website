# Jane Kenny Portfolio — Notes

## Before publishing

- [ ] Replace placeholder headshot (`assets/placeholder-headshot.svg`)
- [ ] Update contact email, phone, and X/Twitter in `index.html`
- [ ] Confirm clip URLs still resolve
- [ ] Optional: add resume PDF link in About buttons

## Refreshing clips

From `Jane_Website/`:

```bash
python3 scripts/fetch-articles.py
```

Podcast appearances are listed in `data/podcasts.json`.

This refreshes 12 **curated** SF Standard stories (mixed beats — Cal, Bay FC, Sharks, Valkyries, etc.) with thumbnails. Edit the `CURATED` list in `scripts/fetch-articles.py` to change selections. Full archives link out to:

- [SF Standard author page](https://sfstandard.com/author/jane-kenny/)
- [Daily Cal profile](https://www.dailycal.org/users/profile/jane%20kenny/)

## Local preview

```bash
cd Jane_Website
python3 -m http.server 8080
```

Open http://localhost:8080

## Resume section

Edit `data/experience.json` to update roles and bullets.
