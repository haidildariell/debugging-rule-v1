# The One-Sentence Debugging Rule

One debugging rule, one sentence, 177 characters: hunt down silent failures — search the repo for `except Exception: pass` with ripgrep and replace each hit with a logged raise before rerunning the failing job.

`main.py` writes the rule to `<MAKEFUN_OUTPUT_DIR>/entry.txt`. Deterministic, standard library only, no network.

Built for the make.fun bounty "The One-Sentence Debugging Rule".

[![make.fun](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/haidildariell/debugging-rule-v1/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/haidildariell/debugging-rule-v1/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed
