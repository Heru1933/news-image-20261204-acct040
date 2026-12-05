# Build notes — news-image-20261204 (acct040)

## Image

- `entry.png` (1024×1024, 977,691 bytes, sha256
  `33c29feafe0ca20245176900fd31239f665f0fd89871ec8047c751f74a3f23c8`)
  is pre-rendered: a 42-story newspaper front page for Friday
  4 December 2026, matching the user's reference layout (navy header,
  numbers strip, UTC timeline, 15 drawn heroes, 27 in-brief stories,
  numbered world map with real Natural Earth coastlines).
- This account's variant differs from the approved reference only in
  the 15 drawn hero illustrations (seeded per account); layout, text,
  numbers, chart and map are identical.
- Hero 2 (Bitcoin) is a candlestick downtrend chart ($53k → $42k) with
  a drawn ₿ coin; the map uses real coastlines, not hand-drawn shapes.
- `main.py` is a fresh copy-entrypoint written for this account: it
  copies `entry.png` to `$MAKEFUN_OUTPUT_DIR` (fallback: a temp folder
  outside the repo), verifies the copy by sha256, and exits 0.
  Stdlib only; it never writes inside the repo.

## Stories and dates

- 42 stories, all first published on 4 December 2026: 26 from the
  user's hard-news file (Part A) and 16 from same-day research.
- Excluded on date grounds: the Sarov blast (evening of 3 December)
  and reference-only items never verified in either source.
- Bitcoin figures use full-day verified numbers: broke below $50,000
  first time since August 2024; evening flush to ~$42,000; close
  ~$45,358, down ~14%.
- Each hero is tagged CONFIRMED, OFFICIAL or REPORTED.

## Checks

- `git ls-files | grep -i -E "ttf|otf"` must be empty (no font files
  committed).
- Kit-check via the make.fun CLI (kit level 98, not re-downloaded).
