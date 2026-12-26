# The Funniest One-Line Excuse for Being Late to Work

![make.fun bounty](https://make.fun/badge/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35.svg)
![rank](https://make.fun/badge/Guntursap/makefun-late-work-excuse/rank.svg)
![reward](https://make.fun/badge/Guntursap/makefun-late-work-excuse/reward.svg)

> Sorry I'm late — my alarm went off at 7, but I negotiated it down to a strongly worded suggestion, then slept through the appeal.

One punchy, speakable line (129 characters): the alarm gets bargained
down from an order to a mere suggestion, and the sleeper even misses
the appeal. No traffic, no broken train — just a negotiation everyone
who has ever hit snooze has already lost.

## Run

```bash
python3 main.py
```

Prints the excuse as a single line. Standard library only, fully
deterministic. If `MAKEFUN_OUTPUT_DIR` is set, the same line is also
written to `output.txt` inside that directory:

```bash
MAKEFUN_OUTPUT_DIR=./out python3 main.py
cat ./out/output.txt
```

## License

MIT — see [LICENSE](LICENSE).
