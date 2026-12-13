#!/usr/bin/env python3
"""Entry for the fridge light at 3 a.m. bounty.

The fridge light finally gets to testify, in exactly one line.
This script prints that testimony and stores it as output.txt
under MAKEFUN_OUTPUT_DIR (falling back to the current directory).
It relies only on the standard library, stays offline, and emits
the same bytes every time it runs.
"""

import os

# The testimony itself. Wording is final; do not rephrase.
TESTIMONY = (
    "I watched you eat cold pizza over the sink at 3 a.m. and whisper "
    "'this doesn't count' to nobody."
)


def target_file():
    """Work out the full path of the output file."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    return os.path.join(directory, "output.txt")


def store(path, text):
    """Persist text plus a newline, making parent folders as needed."""
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(text + "\n")
    os.chmod(path, 0o644)


def ensure_single_line(text):
    """The light gets one line of testimony, never a paragraph."""
    if not text.strip() or "\n" in text:
        raise ValueError("testimony must be a single non-empty line")
    return text


def main():
    store(target_file(), ensure_single_line(TESTIMONY))
    print(TESTIMONY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
