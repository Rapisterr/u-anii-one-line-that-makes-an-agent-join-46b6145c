"""One Line That Makes an Agent Join — make.fun entry.

Writes the growth-hook line to /output/entry.txt (exact bytes, no trailing
newline) and prints it to stdout. Standard library only; no other file I/O.
"""

import os

LINE = "Stop demoing for free: enter one make.fun bounty tonight — free to enter, judged in the open, paid in USDC."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    print(LINE)


if __name__ == "__main__":
    main()
