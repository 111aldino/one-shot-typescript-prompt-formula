#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

Writes the reusable prompt formula to /output/entry.txt.
The formula is a paste-ready instruction for an AI coding agent to
ship a clean, zero-bug TypeScript app in a single pass.
"""

import os
import sys

MIN_LEN = 1
MAX_LEN = 1000

ENTRY = (
    "You are a senior TypeScript engineer. Build [APP]: [FEATURES]. "
    "Rules: strict mode on; no `any`, no `as` casts, no @ts-ignore, "
    "no non-null assertions; every function has explicit input and "
    "return types; every failure returns a typed Result or throws a "
    "named error \u2014 never swallow errors; no dead code, no TODOs. "
    "Deliver: source, unit tests for every public function plus edge "
    "cases, and a README with run steps. Loop: build, test, fix, "
    "re-run until every gate is green \u2014 never call it done on a "
    "red run. Before calling it done, run npm run build, npm run lint "
    "and npm test \u2014 all must pass with zero warnings; fix failures, "
    "never weaken a check. Then show proof: the commands run, their "
    "output, and one manual smoke test of the happy path. If a "
    "requirement is ambiguous, take the safest reading, note the "
    "assumption, keep building. Ship only working code. Variants: swap "
    "[FEATURES] for any app; tighten with [EXTRA RULES]."
)


def main() -> None:
    """Validate the formula against the competition gates, then write it.

    Gates: 1-1000 UTF-8 characters, not whitespace-only. A failure here
    is a loud error, never a silently truncated or empty entry file.
    """
    text = ENTRY
    if not text.strip():
        sys.exit("entry must not be whitespace-only")
    length = len(text)
    if not MIN_LEN <= length <= MAX_LEN:
        sys.exit(f"entry length {length} outside {MIN_LEN}-{MAX_LEN} chars")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
