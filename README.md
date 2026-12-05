# news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/qq593895126/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/qq593895126/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A program that writes a 1024×1024 summary image of the top world news of Friday, 4 December 2026 to `/output/entry.png`.

## Run it

```sh
python3 main.py
# writes /output/entry.png
# or: OUTPUT_DIR=./output python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>

## What it does

`main.py` writes the summary image to `/output/entry.png`.
The image is a 1024×1024 (PNG, ~130 KB) one-page summary of the
top world news of Friday, 4 December 2026. It is bundled in this
repo at `assets/entry.png` and rendered by `render.py` (Python/Pillow,
deterministic vector text — no AI image generation, so every word is
spelled exactly as written).

## Stories covered (all verified from reporting published 4 Dec 2026)

1. **Sarov blast** — An explosion at Russia's Federal Nuclear Centre
   in Sarov killed five staff; officials said radiation levels were
   normal and there was no threat to the public (AP).
2. **Houthi strike** — Yemen's Iran-aligned Houthis struck a military
   base in Saudi Arabia, killing Syria's navy commander and three
   other Syrian military officers (AP, via Just Security).
3. **Fake transcript** — The Kremlin read out a bogus transcript of a
   purported call between UK Prime Minister Andy Burnham and French
   President Emmanuel Macron; London and Paris denounced it as fake
   (Just Security / AP).
4. **Kim returns** — North Korean leader Kim Jong-un wrapped up his
   state visit to China and returned home to Pyongyang (SCMP).
5. **González returns** — Edmundo González, widely recognised as the
   winner of Venezuela's presidential election, returned from exile
   (AP).
6. **EU arms Ukraine** — The European Union released nearly €1.8
   billion in additional defence funding for Ukraine, expected to
   support air defence and other priority needs (Open Chronicle).

## Files

- `main.py` — entry program, copies the image to `/output/entry.png`
- `assets/entry.png` — the summary image (1024×1024, ≤1 MiB)
- `render.py` — the script that renders the image from the story list
- `README.md` — this file
- `LICENSE` — MIT License
