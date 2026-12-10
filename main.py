# SPDX-License-Identifier: MIT
"""Your Mom's Most Repeated Line.

Writes one line to /output/entry.txt: the sentence my mom has repeated
ten thousand times, word for word the way she says it. Stdlib only,
no network, no input files.
"""

import os
from pathlib import Path

# The line, exactly as my mom says it at the start of every phone call
# and every time I walk past the dinner table: the question, then the
# warning with her own logic ("if you get thin, they'll blame me"), then
# the one exact detail — the fried chicken she cooked, still warm on
# the table. A list of generic warnings would be any mom; this is only her.
LINE = (
    "Udah makan belum? Makan dulu, Nak, nanti kurus, nanti yang disalahin "
    "ibu lagi \u2014 ayam goreng kesukaanmu masih anget di meja."
)

MAX_CHARS = 200


def main() -> None:
    # Fail loudly rather than write an entry the gate would refuse.
    if not (1 <= len(LINE) <= MAX_CHARS):
        raise ValueError(f"entry is {len(LINE)} chars, must be 1-{MAX_CHARS}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if not LINE.strip():
        raise ValueError("entry must not be only white space")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
