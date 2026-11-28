# The World Today — Friday, 27 November 2026

[![make.fun bounty](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/c/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/fakhribot/makefun-news-image-20261127/rank.svg)](https://make.fun/c/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/fakhribot/makefun-news-image-20261127/reward.svg)](https://make.fun/c/news-image-20261127)

Entry for the [news-image-20261127](https://make.fun/c/news-image-20261127)
bounty: sum up 27 November 2026's world news in one image.

## The image

`entry.png` (1024×1024, 87,190 bytes, flat 2D, warm cream, low contrast,
faceless) is a newspaper front page, **THE WORLD TODAY / Friday, 27
November 2026**, with five numbered panels — one story each:

1. **EU summit ends with no deal on budget and Ukraine loan** —
   €45bn Ukraine loan stalled.
2. **Houthi strike hits Aramco refinery in Jazan** — 400,000 barrels a
   day; 1 worker killed.
3. **Congo Ebola cases pass 12,000** — 5,904 deaths; no approved vaccine.
4. **New Zealand election ends in deadlock** — coalition 65 of 130 seats,
   one short.
5. **Storm aftermath leaves 900,000 without power** — Macy's 100th parade
   postponed to Saturday. (The storm itself was 26 Nov; the 27 Nov news is
   the aftermath — outages and the parade postponement.)

Every fact was checked against at least two news sources before drawing.
Full research notes: `news-image-20261127-riset-berita.md` in the project
files (not part of this repo).

## How it is made

No AI image generation. The picture is drawn from scratch with Pillow
primitives (`draw_entry.py`): every shape and every letter is exact, so
nothing can be misspelled or garbled. `main.py` only validates the PNG
(1024×1024, ≤ 1 MiB, sha256) and copies it byte-for-byte to
`/output/entry.png`.

## Reproduce

```sh
python3 draw_entry.py   # draws entry.png
python3 main.py         # validates + copies to /output/entry.png
```

Deterministic: two runs of `draw_entry.py` produce byte-identical
`entry.png`.

```
sha256: 310e186603b38c9526673da9a4ad54701a1ae04de13e6a8b8a3e29c7a1d30075
```

## License

MIT — see `LICENSE`.
