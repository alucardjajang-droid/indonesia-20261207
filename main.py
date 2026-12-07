"""Copy the Indonesia in One Line entry text to the output directory.

Reads text.txt next to this script and writes it to /output/entry.txt,
resolving the output directory from MAKEFUN_OUTPUT_DIR, then /output,
then the script directory. Stdlib only.
"""

import os
import shutil
import sys


def resolve_output_dir():
    """Resolve the output directory, preferring MAKEFUN_OUTPUT_DIR."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return os.path.dirname(os.path.abspath(__file__))


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(script_dir, "text.txt")
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")

    with open(src, "r", encoding="utf-8") as fh:
        text = fh.read()
    if not text.strip():
        raise SystemExit("entry text must not be empty or only whitespace")
    if len(text) > 280:
        raise SystemExit("entry text exceeds 280 characters")
    # The sealed scorer counts characters, not bytes; the text file is
    # written with a trailing newline, so strip it before counting so the
    # gate sees exactly the entry text.
    if len(text.rstrip("\n")) > 280:
        raise SystemExit("entry text exceeds 280 characters")

    if os.path.abspath(src) == os.path.abspath(dst):
        return 0
    shutil.copyfile(src, dst)

    with open(dst, "r", encoding="utf-8") as fh:
        copied = fh.read()
    if copied != text:
        raise SystemExit("copied entry does not match source")
    return 0


if __name__ == "__main__":
    sys.exit(main())
