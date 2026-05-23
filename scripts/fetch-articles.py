#!/usr/bin/env python3
"""Refresh curated SF Standard featured clips (with og:image thumbnails) in data/articles.json."""
import json
import re
import urllib.request

OUT = "data/articles.json"

# Curated mix of Bay Area sports — 12 clips total
CURATED = [
    (
        "The $1 billion bet: The Bay Area is at the cutting edge of a women's sports boom",
        "https://sfstandard.com/2026/05/07/golden-state-valkyries-valuation-bay-area/",
        "2026-05-07",
        "Women's Sports",
    ),
    (
        "Behind the scenes with Tosh Lupoi: Why Cal’s new football coach was made for this job",
        "https://sfstandard.com/2026/04/19/scenes-tosh-lupoi-cal-s-new-football-coach-made-job/",
        "2026-04-19",
        "Cal Football",
    ),
    (
        "From Snapchat to stardom: Meet the best friends who are the future of Bay Area soccer",
        "https://sfstandard.com/2026/04/15/snapchat-stardom-meet-best-friends-who-future-bay-area-soccer/",
        "2026-04-15",
        "Bay FC",
    ),
    (
        "After a stunning draft-day trade, Valkyries GM Ohemaa Nyanin declines to talk strategy",
        "https://sfstandard.com/2026/04/13/flaujae-johnson-valkyries-wnba-draft-pick/",
        "2026-04-13",
        "Valkyries",
    ),
    (
        "The Bay Area soccer star traveling 5,000 miles for a home game",
        "https://sfstandard.com/2026/04/10/naomi-girma-uswnt-san-jose-friendly/",
        "2026-04-10",
        "Soccer",
    ),
    (
        "Everyone wants to own a piece of the Bay Area’s new women’s sports franchise",
        "https://sfstandard.com/2026/04/02/everyone-wants-piece-bay-area-s-new-women-s-sports-franchise/",
        "2026-04-02",
        "Women's Sports",
    ),
    (
        "55 players, 11 coaches, and one big bet: A women’s tackle football team storms Oakland",
        "https://sfstandard.com/2026/03/17/womens-tackle-football-golden-state-storm/",
        "2026-03-17",
        "Women's Sports",
    ),
    (
        "The British invasion of Bay FC",
        "https://sfstandard.com/2026/03/12/bay-fc-emma-coates-kay-cossington/",
        "2026-03-12",
        "Bay FC",
    ),
    (
        "A quiet trade deadline doesn’t mask the Sharks’ reality: The outlook has changed",
        "https://sfstandard.com/2026/03/07/macklin-celebrini-san-jose-sharks-deadline/",
        "2026-03-07",
        "Sharks",
    ),
    (
        "Andrew Luck and Ron Rivera want to beat each other. They also need each other",
        "https://sfstandard.com/2025/10/24/ron-rivera-cal-andrew-luck-stanford/",
        "2025-10-24",
        "Cal & Stanford",
    ),
    (
        "How the Bay became the new capital of women’s sports",
        "https://sfstandard.com/2025/08/23/bay-fc-oracle-park-valkyries-wnba/",
        "2025-08-23",
        "Women's Sports",
    ),
    (
        "Sue Bird Ready to Continue USA Basketball Legacy",
        "https://www.usab.com/news/2025/05/sue-bird-ready-to-continue-usa-basketball-legacy",
        "2025-05-08",
        "USA Basketball",
        "USA Basketball",
    ),
]


def usab_og_image(url):
    u = url if url.endswith("/") else url + "/"
    try:
        page = fetch(u)
        m = re.search(r'content="(https://www\.usab\.com/imgproxy/[^"]+)"', page)
        return m.group(1) if m else ""
    except OSError:
        return ""


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", errors="replace")


def og_image(url):
    u = url if url.endswith("/") else url + "/"
    try:
        page = fetch(u)
        m = re.search(r'property="og:image"[^>]+content="([^"]+)"', page, re.I)
        if not m:
            m = re.search(r'content="([^"]+)"[^>]+property="og:image"', page, re.I)
        return m.group(1) if m else ""
    except OSError:
        return ""


def main():
    featured = []
    for row in CURATED:
        title, url, date, category = row[0], row[1], row[2], row[3]
        publication = row[4] if len(row) > 4 else "The San Francisco Standard"
        image = usab_og_image(url) if "usab.com" in url else og_image(url)
        featured.append(
            {
                "title": title,
                "url": url.rstrip("/"),
                "date": date,
                "category": category,
                "image": image,
                "publication": publication,
            }
        )

    featured.sort(key=lambda x: x.get("date", ""), reverse=True)

    payload = {
        "featuredClips": featured,
        "sources": {
            "sfStandard": "https://sfstandard.com/author/jane-kenny/",
            "dailyCalProfile": "https://www.dailycal.org/users/profile/jane%20kenny/",
            "dailyCalSearch": "https://www.dailycal.org/search/?a=1fe5f042-93e4-11ee-85ba-f3422ddb6655&s=start_time&sd=desc",
        },
        "moreWork": {
            "sfStandard": {
                "label": "The San Francisco Standard",
                "url": "https://sfstandard.com/author/jane-kenny/",
                "description": "Valkyries, Cal & Stanford, Bay FC, Sharks, and more",
            },
            "dailyCal": {
                "label": "The Daily Californian",
                "url": "https://www.dailycal.org/users/profile/jane%20kenny/",
                "description": "80+ stories on Cal football and basketball",
            },
        },
    }
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)
    print(
        f"Wrote {len(featured)} curated clips "
        f"({sum(1 for a in featured if a.get('image'))} with images)"
    )


if __name__ == "__main__":
    main()
