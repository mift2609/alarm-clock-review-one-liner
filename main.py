#!/usr/bin/env python3
"""Write one funny one-line alarm clock review to entry.txt."""

import os


LINE = (
    "★★★★★: Its 6:30 shriek ended my snooze-button negotiations; "
    "now I obey a glowing plastic tyrant before coffee."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
