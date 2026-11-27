# Sum up 27 November's world news in one image

[![news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/c/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Hadivans/mf-news-image-20261127/rank.svg)](https://make.fun/c/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Hadivans/mf-news-image-20261127/reward.svg)](https://make.fun/c/news-image-20261127)

Entry for the [make.fun](https://make.fun/c/news-image-20261127) competition
**"Sum up 27 November's world news in one image"** (news-image-20261127).

## The image

A newspaper front page, **THE WORLD — FRIDAY, 27 NOVEMBER 2026**, summing up
six verified stories from 27 November 2026:

1. **EU summit ends in deadlock** — EU leaders leave Brussels with no deal on the
   2028–2034 budget or a €45bn loan for Ukraine.
2. **Two Italians killed in Kuwait drone strike** — a drone hits a Kuwaiti military
   site; Italy and Kuwait blame Iran, Tehran denies any role.
3. **Thanksgiving storm cuts power to 900,000** — storms sweep the US East Coast,
   flooding towns and forcing the first-ever postponement of the Macy's parade.
4. **Hackers breach US Air Force cloud** — intruders break into Cloud One, the Air
   Force's flagship cloud platform, sources tell Reuters.
5. **Election deadlocks in NZ** — final count gives the ruling coalition 65 of 130
   seats, one short of a majority; the Opportunity Party decides.
6. **Congo Ebola outbreak passes 12,000 cases** — 12,021 confirmed cases and
   5,904 deaths as fighting in Ituri disrupts the aid response.

Sources: Reuters, Associated Press, BBC.

## How it runs

`main.py` (Python 3.13, standard library only, no network) copies the
pre-rendered `entry.png` (1024×1024, under 1 MiB) to `/output/entry.png`.
Both runs write the same bytes.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
