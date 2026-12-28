import os
import re
from pathlib import Path

SPECIAL = re.compile(rb'[",\n]')


def count_fields(data):
    """One field count per LF-terminated line, by the brief's scanner.

    Only comma (U+002C), double-quote (U+0022) and LF matter, and all
    three are single bytes that never occur inside a multi-byte UTF-8
    sequence, so scanning the raw bytes is exact for any script, emoji,
    BOM, NUL or control character in the file. A double-quote toggles
    the in-quotes flag wherever it stands, except that a double-quote
    immediately followed by another while inside quotes consumes both
    as one literal quote and leaves the flag on. A comma while the flag
    is off starts a new field. The flag resets at every LF.
    """
    out = []
    append = out.append
    fields = 1
    in_quotes = False
    skip_until = -1
    size = len(data)
    for match in SPECIAL.finditer(data):
        pos = match.start()
        if pos < skip_until:
            continue
        byte = data[pos]
        if byte == 10:  # LF ends the line, and only LF does
            append(str(fields))
            fields = 1
            in_quotes = False
        elif byte == 44:  # comma
            if not in_quotes:
                fields += 1
        else:  # double-quote
            if in_quotes and pos + 1 < size and data[pos + 1] == 34:
                skip_until = pos + 2
            else:
                in_quotes = not in_quotes
    if data and not data.endswith(b"\n"):
        append(str(fields))
    return out


def main():
    input_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR", "/input"))
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    inputs = sorted(input_dir.glob("*.in"))
    if not inputs:
        inputs = sorted(p for p in input_dir.iterdir() if p.is_file())
    output_dir.mkdir(parents=True, exist_ok=True)
    for source in inputs:
        counts = count_fields(source.read_bytes())
        text = "".join(count + "\n" for count in counts)
        (output_dir / (source.stem + ".out")).write_bytes(text.encode("ascii"))


if __name__ == "__main__":
    main()
