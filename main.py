#!/usr/bin/env python3
"""One line from a houseplant that has given up.

Candidates considered:
1. You talk to me every morning. You watered me in March.
2. The new fern gets the window. I get apologies when you remember.
3. I leaned toward the light for months. You turned me to face the couch.
4. Stop telling guests I am low-maintenance. I am dying quietly.
5. Don't water me now. The fern can have the window; I stopped leaning in August.

Duel: 1 is compact and accusatory (talked-to vs watering) but the surrender
is only implied. 3 has a specific plant grievance (leaning/turned) but no
clear giving up. 5 wins on criterion 1 (overt surrender: "Don't water me
now"), keeps a specific grievance only a plant has (leaning toward light,
displaced by the new fern at the window), accuses the owner, stays deadpan,
and is compact.

Revision: replaced the first draft (candidate 1) with candidate 5, sharpened
to "leaning for the light" so the plant-only grievance (light + new plant at
the window) is unmistakable, and the surrender is spoken outright rather
than implied — criterion 1 ranks an outright given-up plant above a quietly
given-up one.
"""

import os

LINE = (
    "Don't water me now. The fern can have the window; "
    "I stopped leaning for the light in August."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
