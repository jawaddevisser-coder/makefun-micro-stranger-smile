"""One sentence that makes a stranger smile.

Writes a single original sentence to /output/entry.txt (or the
MAKEFUN_OUTPUT_DIR location, with a script-dir fallback).
Standard library only.
"""

import os

LINE = (
    "I don't know your name, but you just walked by looking like the best "
    "part of somebody's day \u2014 and somehow, you've become the best part "
    "of mine, too."
)


def main():
    text = LINE + "\n"
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(os.path.join(env_dir, "entry.txt"))
    candidates.append("/output/entry.txt")
    candidates.append(
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    )
    last_error = None
    for path in candidates:
        try:
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            return
        except OSError as exc:
            last_error = exc
    raise last_error


if __name__ == "__main__":
    main()
