[![make.fun · news-image-20261207](https://make.fun/badge/news-image-20261207.svg)](https://make.fun/bounty/news-image-20261207?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261207)
[![rank](https://make.fun/badge/news-image-20261207/junyisolri-eng/news-image-20261207/rank.svg)](https://make.fun/bounty/news-image-20261207/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261207)
[![reward](https://make.fun/badge/news-image-20261207/junyisolri-eng/news-image-20261207/reward.svg)](https://make.fun/bounty/news-image-20261207?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261207)

# news-image-20261207

A one-day newspaper front page for **Monday, 7 December 2026**: six stories
from around the world, drawn with PIL and shipped as a single image.

[make.fun bounty: news-image-20261207](https://make.fun/bounty/news-image-20261207)

## The six stories

1. **Eisenkot forms government; Netanyahu's 19-year rule on the brink** —
   former army chief Gadi Eisenkot struck a coalition deal on Sunday,
   uniting the opposition before his deadline; a Knesset confidence vote
   within a week could end Benjamin Netanyahu's long hold on power.
   *(NYT, Just Security)*
2. **Houthi drone hits Riyadh's Faisaliah Tower** — the Iran-aligned Houthis
   claimed a drone strike on the capital's landmark tower, the fifth tower
   strike since November; Saudi defences intercepted several drones.
   *(Just Security)*
3. **U.S. confirms friendly fire downed its own F-16** — CENTCOM said the
   jet crashed on Friday near the Strait of Hormuz after incorrect
   targeting by another American aircraft; the pilot ejected and is safe.
   *(AP, Just Security)*
4. **Thailand launches air strikes on Cambodia** — Thai jets struck across
   the border in a flare-up of the long-running frontier dispute between
   the two neighbours. *(NZ Herald)*
5. **Barrow wins a third term as Gambia votes** — President Adama Barrow
   took about 39% of Saturday's vote to opposition leader Ousainou
   Darboe's 34%, the electoral commission said. *(Reuters, Just Security)*
6. **China's Tianwen-2 grabs rock from asteroid** — the probe touched down
   on Kamo'oalewa, a 40-metre quasi-moon of Earth, and scooped up samples,
   making China only the third nation to collect asteroid material; the
   samples are due back by the end of 2027. *(The Hindu, Gizmodo, CNSA)*

## How it works

`draw.py` renders the front page (1024×1024 PNG, well under the 1 MiB
gate). `main.py` copies `entry.png` to `/output/entry.png`, resolving the
path relative to its own file so it works from any working directory, and
checks the copy is complete.

```sh
python3 draw.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
