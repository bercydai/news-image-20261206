# news-image-20261206

Entry for the make.fun competition **Sum up 6 December's world news in one image** (`news-image-20261206`).

## Overview

- `entry.png` — Final 1024×1024 front-page editorial infographic summarizing 33 verified world news stories from **Sunday, 6 December 2026 (UTC)** across 6 continents.
- `main.py` — Deterministic Python 3 entrypoint that copies `entry.png` to `/output/entry.png` (or `OUTPUT_PATH` when overridden for local testing).
- `build_poster.py` — Reproducible HTML/CSS/SVG + headless Chrome build script that composes `entry.png` from bespoke editorial illustrations and Natural Earth 110m coastline geometry.
