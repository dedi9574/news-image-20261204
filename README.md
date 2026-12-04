# News Front Page 4 December — THE DAILY GLOBE

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/dedi9574/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/dedi9574/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Built for the [news-image-20261204 bounty on make.fun](https://make.fun/bounty/news-image-20261204): sum up 4 December's world news in one image.

A one-page newspaper front page for Friday 4 December 2026, rendered as a
deterministic 1024x1024 PNG.

## How it works

Run `python3 main.py`. It writes `entry.png` to `$MAKEFUN_OUTPUT_DIR`
(default `/output`).

Everything is drawn in code with the Python standard library only
(`os`, `struct`, `zlib` — no Pillow, no external assets, no network):

- A hand-made 5x7 bitmap font (A–Z, 0–9 and punctuation), rendered at
  several scales for the masthead, headlines and body text.
- A small word-wrap helper that lays out each story inside its column.
- The lead image — a Saudi military base in the desert after a strike,
  with smoke, fire, barracks and a watchtower — is drawn from plain shapes.

The output is fully deterministic: running the script twice produces a
byte-identical PNG.

## What's on the page

- **Lead:** Houthi strike on a Saudi military base kills Syria's navy
  commander and three Syrian officers.
- **Venezuela:** Exiled leader Edmundo González returns home after two
  years in Spain, greeted by crowds and Nobel laureate Machado after
  Maduro's removal.
- **Europe:** The Kremlin reads out a bogus transcript of a purported
  call between Britain's Andy Burnham and France's Emmanuel Macron;
  London and Paris denounce it as fake.
- **Berlin:** Germany summons Russia's ambassador after a drone strike
  damaged its Kyiv embassy and pledges more IRIS-T missiles to Ukraine.
- **Tech:** NVIDIA chief Jensen Huang testifies at a Senate hearing over
  alleged chip smuggling to China; tech firms urge encryption upgrades.
- **Gaza:** About 500 international troops could deploy within two
  months as part of a stabilization force.
- **Sarov:** Five killed in a fire at the Federal Nuclear Center;
  officials say radiation is normal.
- **Also today:** EU agrees a 30,000-relocation solidarity pool;
  Serbia's ruling party to boycott the 27 December presidential
  election; Trump signs a permitting overhaul, touts Keystone XL;
  Gaia telescope maps the Milky Way.
- **Markets:** Brent $92.94 (-2.5%) — WTI $84.36 (-3%) — Bitcoin at a
  two-year low.

## License

MIT — see LICENSE.
