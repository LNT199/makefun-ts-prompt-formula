"""Write the one-shot TypeScript prompt formula entry to a file and print it."""

import os

ENTRY = (
    "RED FIRST. You are a senior TypeScript engineer. Build {{APP}} ({{STACK}}) in one pass: "
    "no production code before its failing test exists — paste the red output first, then make it green.\n"
    "Non-negotiable: strict, noUncheckedIndexedAccess, exactOptionalPropertyTypes; no any, no as-casts, "
    "no non-null assertions, no @ts-ignore, @ts-expect-error, eslint-disable. Validate outside input with Zod; "
    "failures return Result<T, E>; throw only for bugs; no empty catch, floating promise, TODO or stub.\n"
    "Every {{ACCEPTANCE}} item gets four tests — happy, empty, hostile, failure — "
    "plus one test that fails if the feature is deleted.\n"
    "Gate: tsc --noEmit, eslint --max-warnings 0, tests, build, smoke; all exit 0, never loosen a rule to pass.\n"
    "Proof or not shipped: red-then-green log per item, exit codes, zero-hit grep for banned tokens, "
    "acceptance-to-test map. {{KIND}}: api — contract test per endpoint; cli — exit code per flag; "
    "web — loading, empty, error state per screen."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
