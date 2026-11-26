[![make.fun · news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/rikisanjaya67/news-image-20261125/rank.svg)](https://make.fun/bounty/news-image-20261125/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/rikisanjaya67/news-image-20261125/reward.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)

# The World in One Day — 25 November 2026

Entry for [make.fun](https://make.fun/bounty/news-image-20261125)'s **"Sum up 25 November's world news in one image"**
bounty (`news-image-20261125`).

## What it is

A one-page newspaper front page for Wednesday, 25 November 2026, with six
stories that defined the day:

1. **Trade (lead)** — US unveils new tariffs on 14 major economies
2. **Conflict** — Houthis hit Riyadh's tallest tower, 11 wounded
3. **Space** — China's Shenzhou-24 docks with its first foreign astronaut
4. **Justice** — Huawei convicted in US trial over Iran business
5. **Economy** — Bangladesh raises garment wages 36% after protests
6. **Tragedy** — At least 30 killed in Cairo fuel tanker fire

Plus an "also today" box: Poland's no-fly zone near the Ukraine border,
Israeli judges urging the key Netanyahu case be dropped, and Sinner's knee
surgery. Every headline was verified against live sources (Reuters,
10 Things Global News, Daily Summary of World) — see `NOTES.md`.

## How it works

- `main.py` (Python 3.13, standard library only, no network) copies the
  pre-rendered `entry.png` to `/output/entry.png`. The copy is byte for
  byte, so two runs write identical output.
- `entry.png` is a JPEG (1024×1024, under 1 MiB). It was composed with
  `build_image.py` (PIL + real Noto Sans fonts, so all text is exactly as
  written) around an AI-generated container-port-at-dusk lead photo
  (`assets/`), illustrating the tariffs lead story.
- `MAKEFUN_OUTPUT_DIR` can stand in for `/output` when testing locally:
  `mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py`

## License

MIT — see `LICENSE`.
