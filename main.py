"""The Funniest Gym Excuse -- make.fun entry.

Writes a single line, the funniest excuse for skipping the gym
today, to entry.txt in the output directory.

Pure standard library, deterministic, no network, no randomness:
every run writes exactly the same line.
"""

import os

EXCUSE = (
    "My trainer texted 'see you at 6' and my phone "
    "autocorrected my reply to 'see you in June'."
)

MAX_CHARS = 200


def _output_dir():
    """Return the first writable output directory, in grader order."""
    for candidate in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "out"):
        if not candidate:
            continue
        try:
            os.makedirs(candidate, exist_ok=True)
            return candidate
        except OSError:
            continue
    raise OSError("no writable output directory found")


def _validate(line):
    """Check the line against the gate: one line, 1-200 characters."""
    if not line:
        raise ValueError("excuse must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError("excuse exceeds 200 characters")
    return line


def main():
    line = _validate(EXCUSE.strip())
    path = os.path.join(_output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
