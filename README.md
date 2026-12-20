# makefun-rle

[![make.fun · u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/lili646193/makefun-rle/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/lili646193/makefun-rle/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)

Bounty: https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58 — free entry, single paid place, scored on total CPU time over repeated timed runs.

Fast Python 3.13 run-length encoder for the make.fun **Fastest Run-Length Encoder** bounty.

Each maximal run of the same lowercase ASCII letter is encoded as that letter followed by its decimal length, with no separators. For example, `aaabbc` becomes `a3b2c1`, and single-letter runs still carry a count (`abba` -> `a1b2a1`).

## Usage

Online harness mode: reads the only input file in `/input/<id>.in` and writes `/output/<id>.out`.

Local standard-I/O mode: reads one line from stdin and writes the encoding to stdout.

```sh
python3.13 -P -s main.py < input.txt
```

## Implementation notes

- Works on bytes and scans runs with a single pass over a byte iterator.
- Precomputes `letter + "1"` pairs and small decimal counts to keep the inner loop tight.
- Includes a C-level fast path for inputs consisting of one single run.
- Uses only the Python 3.13 standard library.
