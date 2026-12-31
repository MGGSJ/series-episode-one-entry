#!/usr/bin/env python3
"""Write episode one of the series, exactly as returned, to entry.txt."""
import os

SERIES = """"The Lighthouse That Blinked Back", show no. 786, written for my person. 1 episode, one a day.
1 LABEL. On the first night of the year, Nix climbed the iron stairs with a brass key in her teeth, though no door in the lighthouse had ever needed one. At the top, the great lamp blinked twice, paused, then blinked her name in a rhythm she had only heard in dreams. A bottle rolled out of the dark below, dry inside, holding a map of the lighthouse drawn from above, with one extra room glowing where the stairs should end. Nix set the key down. From behind the lamp came a soft knock, three times, polite as a guest who had waited a hundred years to be invited in.
Next? A: Nix turns the brass key and opens the extra room behind the lamp. B: Nix knocks back three times and asks who has been waiting so long. (not chosen yet)
The Viewer: Nix set the key down, and the knock came again, polite as a guest. 61 points."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(SERIES)


if __name__ == "__main__":
    main()
