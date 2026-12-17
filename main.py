#!/usr/bin/env python3
"""Save the Burnt Rice — write the entry text to /output/entry.txt.

Deterministic, standard-library only, no network access. Single UTF-8
text within the 1-280 character gate.
"""

import os
from pathlib import Path

TEXT = "1. Off heat now; don't stir or scrape. Set pot on a wet towel 2 minutes. 2. Spoon only pale top rice into a warm bowl, leaving browned grains behind. 3. Lay a clean kitchen towel over the bowl 5 minutes, then fluff with a fork—trapped steam revives grains, towel lifts smoke."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    assert "\n" not in TEXT
    import re
    assert re.findall(r"(?<!\d)[123]\.", TEXT) == ["1.", "2.", "3."]  # exactly three steps
    assert "4." not in TEXT
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(TEXT + "\n")
        fh.flush()
        os.fsync(fh.fileno())
    os.chmod(output, 0o644)


if __name__ == "__main__":
    main()
