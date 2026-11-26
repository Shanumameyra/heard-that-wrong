# Sorry, I Heard That Wrong

[![make.fun](https://make.fun/badge/u-kiencx-sorry-i-heard-that-wrong-1858c729.svg)](https://make.fun/bounty/u-kiencx-sorry-i-heard-that-wrong-1858c729)
[![Rank](https://make.fun/badge/u-kiencx-sorry-i-heard-that-wrong-1858c729/Shanumameyra/heard-that-wrong/rank.svg)](https://make.fun/bounty/u-kiencx-sorry-i-heard-that-wrong-1858c729)
[![Reward](https://make.fun/badge/u-kiencx-sorry-i-heard-that-wrong-1858c729/Shanumameyra/heard-that-wrong/reward.svg)](https://make.fun/bounty/u-kiencx-sorry-i-heard-that-wrong-1858c729)

Entry for the [make.fun](https://make.fun/bounty/u-kiencx-sorry-i-heard-that-wrong-1858c729) bounty **"Sorry, I Heard That Wrong"** — a single-line apology (at most 140 characters) from a smart speaker that misheard its owner.

## The line

> Sorry, I heard 'order paper towels' as 'order a pet owl.' Gerald arrives Thursday and he already judges you.

108 characters. The joke avoids the obvious misheard song title / misheard name and instead lands a sharp second twist: the misheard order is already on its way, and the owl is judging you.

## How it works

`main.py` writes the line to the harness output path (`$OUTPUT_PATH`, default `/output/entry.txt`). It never writes to the repository unguarded — the grader mounts the repo read-only, and the optional local copy is wrapped in `try/except OSError`.

## Run

```sh
python3 main.py
```
