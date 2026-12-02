"""DaylightPass: sell sunscreen to a vampire, in one line.

The entry program for the make.fun competition
"Sell Sunscreen to a Vampire". It writes a single sales line to
/output/entry.txt (or $OUTPUT_DIR/entry.txt).

The line sells daylight back to a vampire father: not survival, but the
one morning in six centuries that actually matters -- his daughter's
noon graduation. Sunscreen is framed as a day pass, the one thing that lets a vampire
take a place in daytime life.

Standard library only. No network, no secrets, no input files.
"""

import os
import sys

ENTRY = (
    "Your daughter's graduation is at noon, vampire \u2014 this sunscreen "
    "is your day pass to the one morning in six hundred years that "
    "actually matters."
)


def main() -> int:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
