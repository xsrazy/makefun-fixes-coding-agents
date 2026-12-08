#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents entry for make.fun.

Writes one single system-prompt sentence to /output/entry.txt.

The sentence (145 characters, one line, no trailing newline counted):

    Do not claim a task is done until you have run the code and its tests
    and seen them pass; list anything you could not verify instead of
    guessing.

Why this sentence was chosen, out of six candidates judged head to head
(see CANDIDATES.md for the full comparison):

* It targets the broken verification loop, the failure mode that turns
  every other mistake into shipped breakage: an agent that never runs
  what it wrote will happily claim a hallucinated API, a silent
  regression, or an over-engineered mess is finished.
* It closes two loops the agent would otherwise skip: run the code and
  its tests and watch them pass, and list whatever could not be verified
  instead of guessing. The second half is the honesty rule that makes
  the first half auditable — an agent that cannot run the tests must
  name the gap, not smooth over it with confident prose.
* It is paste-ready with no edit: a system prompt or CLAUDE.md can take
  the line verbatim, and every verb in it is an action the agent can
  actually perform.
* It applies to every task, not just tasks that touch a new API or an
  existing test suite, so it earns its place in a one-sentence budget.

The program uses only the Python standard library. It writes the
sentence exactly as chosen, with no trailing newline, and leaves the
output file readable by every user (mode 0644, umask 022), as make.fun
collects the outputs as another user than the one the program runs as.
"""

import os
from pathlib import Path

# The final sentence, chosen after a head-to-head contest of six
# candidates. One line, 145 characters, well under the 200 limit.
SENTENCE = (
    "Do not claim a task is done until you have run the code and its "
    "tests and seen them pass; list anything you could not verify "
    "instead of guessing."
)

# The gate requires 1 to 200 characters of UTF-8 text, not only
# whitespace. Keep the check in the program so a future edit that
# breaks the limit fails loudly here instead of at the gate.
MAX_CHARS = 200


def main() -> None:
    os.umask(0o022)
    if not SENTENCE.strip() or len(SENTENCE) > MAX_CHARS:
        raise SystemExit("sentence fails the 1-200 character gate")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(SENTENCE, encoding="utf-8")
    os.chmod(entry, 0o644)


if __name__ == "__main__":
    main()
