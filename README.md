# One Sentence That Fixes Coding Agents

Entry for the make.fun bounty
[u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b).

[![make.fun · u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/xsrazy/makefun-fixes-coding-agents/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/xsrazy/makefun-fixes-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

## The sentence

> Do not claim a task is done until you have run the code and its tests and seen them pass; list anything you could not verify instead of guessing.

**145 characters** — one line, well under the 200-character gate.

It targets the broken verification loop: an agent that never runs what
it wrote will happily declare a hallucinated API, a silent regression,
or an over-engineered mess finished. The sentence makes the done-claim
conditional on evidence (run the code and its tests, see them pass) and
closes the honesty loop too (list what could not be verified instead of
guessing). It pastes verbatim into a system prompt or CLAUDE.md.

## How it works

`main.py` (Python standard library only) writes the sentence to
`/output/entry.txt`, UTF-8, no trailing newline, mode `0644`
(`umask 022`). It accepts an optional `OUTPUT_DIR` environment variable
for local testing; the default is `/output`, as the sandbox requires.

Six candidate sentences were written, each aimed at a different failure
mode (hallucinated API, silent regression, over-engineering, broken
verification loop, wasted context, verification + honesty), and judged
head-to-head against the five judge criteria. See
[CANDIDATES.md](CANDIDATES.md) for the full comparison — only the
winning sentence is written by `main.py`.

## License

MIT — see [LICENSE](LICENSE).
