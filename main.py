"""The Printer Finally Answers.

Writes one original line, spoken as the office printer itself, to
/output/entry.txt. Pure standard library, deterministic: repeated runs
write byte-identical output.
"""

import os

LINE = (
    "Tray 2 is empty. So am I. After 41,209 sheets, zero thank-yous "
    "and 214 thumps, I have decided: today, the only thing I print "
    "is this sentence."
)


def entry_output_path():
    """Return the entry output path, honouring MAKEFUN_OUTPUT_DIR."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def validate_line(line):
    """Check the line satisfies the bounty gate: 1-240 chars, not blank."""
    if not isinstance(line, str):
        raise TypeError("entry line must be a string")
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if len(line) > 240:
        raise ValueError("entry line must be at most 240 characters")
    return line


def main():
    line = validate_line(LINE)
    path = entry_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
