# Elevator Excuse One-Liner

[![make.fun · u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/kiko719/elevator2-kiko-20261223/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/kiko719/elevator2-kiko-20261223/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)

A one-line English excuse, told in the elevator's own voice, for stopping
between floors. The grudge is concrete and petty — a third-floor laundry
regular who treats the lift as a one-floor taxi — and the punchline lands
in the back half of the line. Standard library only; `main.py` validates
the single-line, ≤160-character brief and writes the entry atomically.

## Output

> I stopped between floors because the third-floor laundry guy was waiting again, and I refuse to be his one-floor taxi for a basket of warm, damp socks.

151 characters, written to `$OUTPUT_DIR/entry.txt` (default `/output/entry.txt`)
followed by a newline.

## Run

```bash
python3 main.py
# or choose the output folder:
OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
