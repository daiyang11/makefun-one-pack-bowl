#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl — make.fun bounty entry.

Writes one complete recipe for upgrading a single pack of instant
noodles to /output/entry.txt (the path the bounty requires).

Also writes the same text to ./output/entry.txt next to this script,
so the result can be checked locally without root access to /output.

The entry text is a fixed, hand-written recipe: deterministic output,
no randomness, no network, no input files. The upgrade hinges on
the broth: peanut butter and sesame oil turn packet water rich.
Three minutes is the whole discipline: any longer and the noodles
surrender; any shorter and the broth never gets its chance.
"""

import os
import sys

ENTRY = (
    "ONE-PACK NOODLE UPGRADE\n"
    "Broth: 500 ml water, 1 tsp soy sauce, 1 tsp sesame oil, "
    "1 tsp peanut butter, 1 minced garlic clove, "
    "1/2 tsp chilli flakes.\n"
    "Protein: 1 sliced sausage (or 100 g tofu).\n"
    "Veg: a handful of spinach, 2 sliced spring onions.\n"
    "Egg: 1 soft-boiled egg.\n"
    "Toppings: sesame seeds, chilli oil.\n"
    "Steps: 1) Boil the water, whisk in the broth boosters (2 min). "
    "2) Add noodles and protein, simmer 3 min on medium heat. "
    "3) Stir in the spinach, cook 30 sec. "
    "4) Off the heat, rest 1 min, then top with the egg, spring "
    "onions, sesame and chilli oil.\n"
    "Variations: (a) tofu + a spoonful of miso instead of sausage; "
    "(b) a squeeze of lime and fresh coriander.\n"
    "Tips: 1) Never cook past 3 min or the noodles go soggy. "
    "2) Peanut butter makes the broth rich, not sweet. "
    "3) Rest the bowl 1 min before eating so the flavours settle."
)


# The gate, spelled out as named constants so the check reads plainly:
# a recipe must be at least one character and at most 1000.
GATE_MIN = 1
GATE_MAX = 1000


def validate_entry(text: str) -> None:
    """Enforce the bounty's gate locally: GATE_MIN to GATE_MAX chars."""
    if not GATE_MIN <= len(text) <= GATE_MAX:
        raise ValueError(
            f"entry is {len(text)} characters, "
            f"must be {GATE_MIN}-{GATE_MAX}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")  # raises if the text is not valid UTF-8


def write_entry(path: str) -> None:
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read back and confirm the file holds exactly the entry text.
    # Read it back: the recipe on disk must match the recipe in memory,
    # gram for gram, minute for minute.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != ENTRY:
            raise IOError(f"verification failed for {path}")


def main() -> int:
    # The gate runs before any file is touched: a recipe over the limit
    # is a bowl nobody gets to taste.
    validate_entry(ENTRY)

    # Primary destination required by the bounty.
    write_entry("/output/entry.txt")

    # Local mirror next to this script, for easy verification.
    # Best-effort only: in the grader sandbox the program directory
    # (/bot) is read-only, so a mirror write there must not fail the run.
    script_dir = os.path.dirname(os.path.abspath(__file__))
    try:
        write_entry(os.path.join(script_dir, "output", "entry.txt"))
    except OSError:
        pass

    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
