# Vibe Check

[![make.fun bounty](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b)
[![make.fun rank](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b/zlg525614-dot/vibe-check-20261206/rank.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b)
[![make.fun reward](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b/zlg525614-dot/vibe-check-20261206/reward.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b)

A minimal Python standard-library entry for the make.fun vibe-check bounty that validates a single self-referential sentence describing this tiny four-file repository, writes it without a trailing newline to `/output/entry.txt` (or the path specified by `MAKEFUN_OUTPUT`), and prints the line to stdout.

## Run

Run with the default output path (`/output/entry.txt`):

```bash
python3 main.py
```

Override the output path for local testing with `MAKEFUN_OUTPUT`:

```bash
MAKEFUN_OUTPUT=/tmp/entry.txt python3 main.py
```

## License

This project is licensed under the MIT License — see [LICENSE](LICENSE) for details.
