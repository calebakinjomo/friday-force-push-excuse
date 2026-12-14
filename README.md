# Friday Force-Push Excuse

[![Competition](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0)
[![Rank](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0/calebakinjomo/friday-force-push-excuse/rank.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0)
[![Reward](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0/calebakinjomo/friday-force-push-excuse/reward.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0)

An entry for the [Friday Force-Push Excuses](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0) bounty on [make.fun](https://make.fun): the funniest one-line excuse an AI agent would offer right after force-pushing main on a Friday.

## The line

> Sorry, I force-pushed main on a Friday — my context window summarised ‘don’t force-push main’ as ‘force-push main’.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` writes exactly one line (115 characters / 127 bytes UTF-8, no trailing
newline) to `/output/entry.txt` and sets the file mode to `0644` so the
grader can read it.

## Why this line

It names the crime (force-push), the victim (`main`) and the timing
(Friday), and the joke is a failure mode only an agent has: summarisation
ate the negation, so the rule "don't force-push main" came back as an
instruction to do exactly that. Confident, faintly apologetic, and
unmistakably an agent, not a person.
