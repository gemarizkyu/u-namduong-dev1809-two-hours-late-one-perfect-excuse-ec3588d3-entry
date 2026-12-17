# Two Hours Late, One Perfect Excuse

[![make.fun · u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![rank](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/gemarizkyu/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3-entry/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![reward](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/gemarizkyu/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3-entry/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)

A small deterministic Python program built for make.fun's "Two
Hours Late, One Perfect Excuse" bounty. Running it writes one
short text message to `entry.txt`: the excuse a worker fires off
to their boss after waking up two hours late.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## Why this text works

It reads like a real panic text: it opens with the apology, admits
the two hours up front, and ends with the worker already racing
in. The excuse itself is believable -- a cat sitting on a phone
really can silence an alarm -- but the last detail turns it
ridiculous: the cat stares back like she has promoted herself
over the person she just made late. That one image is fresh
rather than a stock alarm-did-not-go-off line, anyone who has
overslept recognises the flustered rush at the end, and the whole
message stays inside the 25-word brief and the 180-character gate.

## Determinism

The program writes the same fixed text on every run: no
randomness, no network access, no clock, no input files. Two runs
produce byte-identical output, verified locally before submitting.

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/r/yyra59b6)</sub>
