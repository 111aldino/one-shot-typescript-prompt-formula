# One-Shot TypeScript Prompt Formula

`main.py` writes one paste-ready prompt formula to `/output/entry.txt`
(1–1000 UTF-8 characters). The formula tells an AI coding agent how to
ship a clean, zero-bug TypeScript app in a single pass.

## What the formula covers

1. **Role + task** — senior TypeScript engineer building `[APP]` with
   `[FEATURES]`, so the same text works for any project.
2. **Concrete constraints** — strict mode, no `any`, no `as` casts, no
   `@ts-ignore`, no non-null assertions; explicit types everywhere;
   typed errors, never swallowed; no dead code or TODOs.
3. **Verification loop** — build, test, fix, re-run until every gate is
   green; `npm run build`, `npm run lint`, `npm test` must all pass with
   zero warnings, and failures are fixed, never worked around by
   weakening a check.
4. **Proof before "done"** — the commands run, their output, and one
   manual smoke test of the happy path.
5. **Reusability** — placeholders `[APP]`, `[FEATURES]`, `[EXTRA RULES]`
   plus a variants line, so the formula adapts to any app.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

## License

MIT — see `LICENSE`.
