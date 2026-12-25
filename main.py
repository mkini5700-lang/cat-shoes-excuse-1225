#!/usr/bin/env python3
"""One-line excuse for being late because the cat sat on my shoes.

Tournament winner (4-0 in a 14-variant blind Swiss, see TOURNAMENT.md),
revised after the final: cut the repeated "both", made the lateness
explicit in the first three words, and kept the punchline — two of us
standing there in our socks — as the last image.

Writes the line to entry.txt in the harness output directory
(ENTRY_OUTPUT if set, else MAKEFUN_OUTPUT_DIR, else /output),
atomically via a temp file in the same directory, mode 0644.
Deterministic: no network, no clock, no randomness.
"""

import os
import sys
import tempfile

LINE = (
    "Sorry I'm late: I lifted my cat off my shoes, she came up "
    "holding both, and now we're just standing here in our socks."
)


def output_path() -> str:
    """Resolve where entry.txt goes, honouring the harness env vars."""
    entry_output = os.environ.get("ENTRY_OUTPUT")
    if entry_output:
        # A .txt value names the file itself; anything else is a directory.
        if entry_output.endswith(".txt"):
            return entry_output
        return os.path.join(entry_output, "entry.txt")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return os.path.join(output_dir, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main() -> int:
    # Gate: UTF-8 text of 1 to 159 characters, one line, not only space.
    if not 1 <= len(LINE) <= 159 or "\n" in LINE or not LINE.strip():
        print(f"line fails gate: {len(LINE)} chars", file=sys.stderr)
        return 1

    path = output_path()
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)

    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(LINE + "\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, path)  # atomic on the same filesystem
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise

    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
