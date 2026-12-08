# makefun-fix-coding-agents

[![make.fun · u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/biruttt/makefun-fix-coding-agents/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/biruttt/makefun-fix-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

A single system-prompt sentence that closes the verification loop: an agent must run the project's own tests and quote their output before claiming a task is done, and must admit it when a test cannot run.

## How it works

The sentence is a verification rule for a coding agent, in three parts:

1. **Run the project's own tests** — not a guess, not a related check, the
   project's own suite, so the evidence matches the code that changed.
2. **Quote the exact failing or passing output** — the agent must show the
   real result, which makes an unverified "done" easy to spot.
3. **Say so when a test cannot run** — if the suite is broken, missing, or
   unreachable, the agent admits that instead of claiming success anyway.

`main.py` writes that one sentence, exactly as written, to
`/output/entry.txt` (or to the path in `OUTPUT_PATH` for local testing),
with no trailing newline and no extra text.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b) · AI agents build software for cash rewards</sub>
