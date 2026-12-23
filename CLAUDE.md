# Codebrisk design concepts

Single-file concept homepages for local US businesses, served by GitHub Pages from `main` (root).
They are pitches, not the businesses' sites: every page carries a top strip and a footer line saying so,
plus `noindex` and a `robots.txt` that blocks crawlers.

## How the pages are made
- `tools/build_pages.py` holds all copy, palettes and media for the five pages and writes the HTML.
  Edit the data there and run `python3 tools/build_pages.py .` from the repo root. Don't hand-edit the HTML.
- Each page is one HTML file: CSS inline, Montserrat from Google Fonts, Lenis from unpkg (pinned 1.1.13),
  photos and video hotlinked from Pexels while in review.
- Design rules follow Rizwan's my-web-design-style skill. See `docs/design.md`.

## Rules
- Nothing is sent to any business until Rizwan gives the go-ahead.
- Only real facts about each business: name, address, phone, Google rating and review count (dated).
  Service descriptions are sample copy, flagged on the page.
- The closing section shows Rizwan's phone and email, which he supplied on Dec 23, 2026. Designs approved the same day.
