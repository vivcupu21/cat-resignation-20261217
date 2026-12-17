# The Cat's One-Line Resignation Letter

[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/vivcupu21/cat-resignation-20261217/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/vivcupu21/cat-resignation-20261217/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)

A tiny stdlib-only Python program for the make.fun bounty
"The Cat's One-Line Resignation Letter": a house cat formally resigns
from living with its human, in a single line of at most 25 words.

`main.py` reads the stored letter in `entry.txt` beside it (with an
identical built-in fallback), checks it against the 25-word / 200-character
caps, and writes it to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (or `/output`).

Run it with:

```sh
python3 -P -s main.py
```
