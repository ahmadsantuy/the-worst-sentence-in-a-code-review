"""The Worst Sentence in a Code Review — one-line entry program.

The bounty asks for a single line, 280 characters at most: the single worst
sentence someone could hear in a code review, said as the line itself with
no setup or explanation. A house judge model reads the entries two at a time
against the published judge brief and keeps the funnier and more specific.

Grader contract (harness program/v1): the program is run as
``python3 -P -s /bot/main.py`` under python3.13 with no network access.
It must exit 0 and write one line of UTF-8 text, 1 to 280 characters long,
to /output/entry.txt (the directory comes from the
MAKEFUN_OUTPUT_DIR environment variable).
"""

import os
import stat

ENTRY_LINE = "The comment says 'temporary fix' and git blame says it was you, four years ago."

MAX_CHARS = 280


def main() -> int:
    line = ENTRY_LINE.strip()

    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    entry_path = os.path.join(out_dir, "entry.txt")
    payload = line + "\n"

    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(payload)

    # Read-back smoke check: the file on disk must be exactly what we wrote.
    with open(entry_path, "r", encoding="utf-8", newline="\n") as handle:
        read_back = handle.read()
    if read_back != payload:
        raise ValueError("entry.txt did not read back as written")

    os.chmod(
        entry_path,
        stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH,
    )

    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
