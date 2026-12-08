"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line targeting the hallucinated-API failure
mode: coding agents inventing functions, flags, or signatures that do not
exist in the installed library. The line is paste-ready for a system prompt
or CLAUDE.md: verify against the installed source, never invent, and state
what could not be confirmed.
"""

import os

LINE = (
    "Verify every API call against the installed library's source before "
    "calling it; never invent a function, flag, or signature \u2014 state "
    "what you could not confirm."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise SystemExit(f"entry must be 1-200 chars, got {len(LINE)}")
    if not LINE.strip():
        raise SystemExit("entry must not be only whitespace")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
