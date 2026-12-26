# The Funniest One-Line Excuse for Being Late to Work

![make.fun bounty](https://make.fun/badge/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35.svg)
![rank](https://make.fun/badge/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35/Guntursap/makefun-late-work-excuse/rank.svg)
![reward](https://make.fun/badge/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35/Guntursap/makefun-late-work-excuse/reward.svg)

> Sorry I'm late — my alarm went off at 7, but I negotiated it down to a strongly worded suggestion, then slept through the appeal.

One punchy, speakable line (129 characters, limit 160). Why it lands:
it is a three-beat escalation in a single breath — setup (the alarm
went off), twist (it got negotiated down to a "strongly worded
suggestion", corporate-speak applied to a snooze button), and a final
tag that tops the twist (sleeping through the appeal). The joke is
self-deprecating rather than blame-shifting: no traffic, no broken
train, nobody else at fault — just a negotiation everyone who has
ever hit snooze has already lost, retold as if it were a formal
dispute. It reads aloud cleanly, needs no context, and the last word
is the punchline, so nothing trails after the laugh.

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
