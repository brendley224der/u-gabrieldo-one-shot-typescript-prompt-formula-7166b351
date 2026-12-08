#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

Writes the reusable prompt formula to /output/entry.txt.
Pure standard library; deterministic output.
"""

import os

FORMULA = (
    "You are a senior staff TypeScript engineer. Build {APP}: {FEATURES}, "
    "on {STACK}. Non-negotiable: strict TypeScript (strict, noImplicitAny, "
    "exactOptionalPropertyTypes) - no any, no unknown casts, no "
    "@ts-ignore/@ts-expect-error, no non-null assertions. Every function "
    "has explicit input/output types. Handle every error explicitly with "
    "typed Result<T, E> or discriminated-union errors; never an empty "
    "catch, never swallow a failure; validate external input at the "
    "boundary. Test happy paths and every error branch (unit + "
    "integration). Gate: `npm run build` (tsc --noEmit), `npm run lint`, "
    "`npm test` must all pass with zero errors and zero warnings - nothing "
    "ships until green. Verify: run the full gate, fix every failure, "
    "re-run until clean, then show proof (commands, outputs, test counts) "
    "before calling it shipped. Deliver the app + README (setup, run). "
    "Variants: MINIMAL (prototype: strict types + gate, tests optional); "
    "FULL (as above, plus an end-to-end smoke test)."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
