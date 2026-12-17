"""Write the three-step burnt-rice rescue to /output/entry.txt.

The entry is exactly three steps that preserve the rice's texture
and remove the burnt smell. It must stay within the 280-character
gate for this bounty.
"""

import os
from pathlib import Path

TEXT = (
    "1. Off heat now; don't stir or scrape. Set pot on a wet towel "
    "2 minutes. 2. Spoon only pale top rice into a warm bowl, leaving "
    "browned grains behind. 3. Lay a clean kitchen towel over the bowl "
    "5 minutes, then fluff with a fork—trapped steam revives grains, "
    "towel lifts smoke."
)
MAX_CHARS = 280  # platform gate for this bounty


def main() -> None:
    assert len(TEXT) <= MAX_CHARS, f"entry is {len(TEXT)} chars, gate is {MAX_CHARS}"
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(TEXT + "\n", encoding="utf-8")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
