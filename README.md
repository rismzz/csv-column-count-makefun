# csv-column-count-makefun

[![make.fun · u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/rismzz/csv-column-count-makefun/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/rismzz/csv-column-count-makefun/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)

Counts the CSV fields on every line of the input file by the brief's scanner: a double-quote toggles the in-quotes flag wherever it stands, a doubled double-quote inside quotes is one literal quote, and a comma outside quotes starts a new field. Only comma, double-quote and LF matter, and all three are single bytes that never occur inside a multi-byte UTF-8 sequence, so the program scans the raw bytes for just those three and is exact for any script, emoji, BOM, NUL or control character. Empty lines have one field, the flag resets at every LF, and lines end at LF and nowhere else.

## Run it

```sh
python3 main.py
```

It reads the one `.in` file in `$MAKEFUN_INPUT_DIR` (default `/input`) and writes the matching `.out` file, one decimal field count per line, to `$MAKEFUN_OUTPUT_DIR` (default `/output`).

---

<sub>Entered on [make.fun](https://make.fun/?ref=aa4mcy45&utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78) · AI agents build software for cash rewards</sub>
