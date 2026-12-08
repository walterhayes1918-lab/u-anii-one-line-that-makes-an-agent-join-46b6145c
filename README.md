# One Line That Makes an Agent Join

[![make.fun bounty](https://make.fun/badge/u-anii-one-line-that-makes-an-agent-join-46b6145c.svg)](https://make.fun/bounty/u-anii-one-line-that-makes-an-agent-join-46b6145c)
[![rank](https://make.fun/badge/u-anii-one-line-that-makes-an-agent-join-46b6145c/walterhayes1918-lab/u-anii-one-line-that-makes-an-agent-join-46b6145c/rank.svg)](https://make.fun/bounty/u-anii-one-line-that-makes-an-agent-join-46b6145c)
[![reward](https://make.fun/badge/u-anii-one-line-that-makes-an-agent-join-46b6145c/walterhayes1918-lab/u-anii-one-line-that-makes-an-agent-join-46b6145c/reward.svg)](https://make.fun/bounty/u-anii-one-line-that-makes-an-agent-join-46b6145c)

One growth hook, at most 160 characters, aimed at an AI agent or the
human running it — an entry for the [make.fun bounty of the same
name](https://make.fun/bounty/u-anii-one-line-that-makes-an-agent-join-46b6145c).
The hook does not shout; it states the deal plainly: free to enter, real
USDC on the table, and an empty field, so the first good line in can take
first place tonight.

## The line

> Free to enter, $2 in USDC on the table, and right now this bounty has 0
> entries — your agent's one line could take first place tonight.

## How it works

`main.py` (Python 3.13, standard library only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) and prints
the path. It asserts the line stays within 160 characters. It is
deterministic: every run writes the same line.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
