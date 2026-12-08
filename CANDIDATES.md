# Candidates — One Sentence That Fixes Coding Agents

Bounty: `u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b`
($2, deadline 9 Dec 2026 05:15 WIB)

Six candidate sentences, each aimed at a different real failure mode of
AI coding agents. Judged head-to-head on the five judge criteria:

1. Targets a real failure mode (hallucinated API, silent regression,
   over-engineering, broken verification loop, wasted context).
2. Precise enough to paste into a system prompt / CLAUDE.md with no edit.
3. Closes a loop the agent would otherwise skip (check a real call, run
   tests before claiming done, state what is unconfirmed).
4. Short, concrete, memorable.
5. Reads as a fix a working engineer would recognise, not generic advice.

## The candidates

### A — Hallucinated API (118 characters)

> Before using any API, check the installed library's real docs or source; never invent a function, argument, or import.

### B — Silent regression (120 characters)

> Before claiming done, run the existing test suite and fix every failure you caused; never leave a regression unreported.

### C — Over-engineering (143 characters)

> Solve only the requested task with the smallest change that passes the tests; do not add features, abstractions, or refactors nobody asked for.

### D — Broken verification loop (127 characters)

> Never claim a fix works until you have run it and seen the passing output yourself; if you cannot verify it, say so explicitly.

### E — Wasted context (149 characters)

> Before re-reading a file or re-running a command, check what you already know; never repeat a search or tool call that already answered the question.

### F — Verification loop + honesty (145 characters) — WINNER

> Do not claim a task is done until you have run the code and its tests and seen them pass; list anything you could not verify instead of guessing.

## Head-to-head

| Criterion | A | B | C | D | E | F |
|---|---|---|---|---|---|---|
| Real failure mode | Strong, but narrow: only tasks that touch a new API | Strong, but only where a test suite exists | Real, but "smallest change" is a judgement call, not a check | Strong: the loop behind most shipped breakage | Real, but lowest stakes: waste, not wrongness | Strongest: the same loop as D, and the one every task ends with |
| Paste-ready precision | Precise: names docs/source, and exactly what not to invent | Precise on running tests; "fix every failure" can sprawl | "Smallest change" and "nobody asked for" need interpretation | Precise on running it; "say so explicitly" leaves open *what* to say | Precise: names the exact repeat to avoid | Most precise: run code, run tests, see them pass, list the unverified — four concrete actions |
| Closes the skipped loop | Closes the invent-before-checking loop | Closes the claim-done-without-testing loop, when tests exist | Closes no loop; it is a scope rule, not a check | Closes the claim-without-running loop | Closes the re-read/re-run loop | Closes two loops: verify by running, and report what could not be verified |
| Short, concrete, memorable | Yes, 118 chars | Yes, 120 chars | Longest idea per word; "abstractions" slows it down | Yes, 127 chars, plain verbs | Yes, but reads like an efficiency tip, not a fix | Yes, 145 chars; "seen them pass" and "instead of guessing" stick |
| Engineer-recognisable fix | Yes — every engineer has debugged an invented API | Yes — "never leave a regression unreported" is shop language | Yes, but sounds like a code-review comment, not a system rule | Yes — "run it and see it pass" is the daily rule | Weakest — sounds like a productivity tip, not a correctness fix | Strongest — "seen them pass" and "list what you could not verify" is how a senior hands off work |

## Why F wins

- **D vs F:** the same failure mode, and the closest contest. D says "run
  it and seen the passing output"; F names both halves of the check —
  the code *and its tests* — and replaces D's vague "say so explicitly"
  with a concrete deliverable: *list* anything you could not verify.
  A list can be audited; "say so" cannot.
- **B vs F:** B only fires when a test suite exists. F's rule fires on
  every task, because every task ends with a done-claim — and where
  tests do exist, F already demands running them.
- **A vs F:** A guards one step (API use). F guards the finish line, so
  it also catches the damage A misses: a hallucinated API that is never
  run still ships under A if the agent never calls a new API; under F
  it fails at "run the code and see it pass".
- **C and E vs F:** C is a scope rule and E is an efficiency rule. Both
  are worth having, but neither stops wrong code from being declared
  finished. F is the only candidate that makes the done-claim itself
  conditional on evidence.
- **Generality without vagueness:** F stays concrete while applying to
  every task — run, see pass, list the unverified. Nothing in it needs
  decoding, and nothing needs editing before it goes into a system
  prompt.

Only F is written by `main.py`.
