# Friday 5 PM Hotfix

[![make.fun](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![rank](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/Nebulanime/one-line-hotfix-20261209/rank.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![reward](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/Nebulanime/one-line-hotfix-20261209/reward.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

Entry for the [Friday 5 PM Hotfix: the sharpest one-line commit message](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1) bounty on [make.fun](https://make.fun).

## The entry

> fix: revert Friday's 5 PM deploy; checkout restored

One commit subject, 51 characters (limit: 100). It names what broke — the
Friday 5 PM deploy took checkout down — and that it is fixed, in the fewest
hard words, in conventional `fix:` subject form. The hour itself is the wit:
Friday, 5 PM, revert before the weekend. No pun, no ticket noise, no filler,
no exclamation mark.

## Why this line

Against the judge's brief, in its order:

1. **Genuine hotfix line** — a `fix:` subject, not a slogan or headline.
2. **Sharpness** — 51 characters, 8 words; a tired engineer at 5 PM on a
   Friday reads what broke (the deploy) and that it is fixed (revert;
   checkout restored) at a glance.
3. **Plausibility** — it could sit in a real shared log without
   embarrassment: scope-free `fix:`, a revert, a named system restored.
4. **Wit from the situation** — the joke is the hour itself, Friday 5 PM,
   not a pun bolted on.
5. **Restraint** — no filler, no ticket, no explaining, no exclamation mark.

## Run

```sh
python3 main.py
```

The program validates the line (one line, 1–100 characters, no exclamation
mark) and writes it to `/output/entry.txt`, the artifact the house judge
reads. It reads the file back and fails hard if the bytes do not match.
Deterministic: two runs produce byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
