"""Entry for One Pack, One Seriously Upgraded Bowl.

A complete upgraded instant-noodle recipe: exact amounts for
the broth boost, protein, vegetables, egg and toppings, timed
steps, two variations and three anti-soggy tips.
"""

import os

ENTRY_TEXT = "RAMEN ROYALE: one pack, seriously upgraded. BROTH BOOST: simmer the seasoning in 550 ml water with 1 tbsp soy sauce, 1 tsp sesame oil, 1 tsp sugar, 2 crushed garlic cloves and 3 slices ginger, 3 min. PROTEIN: 100 g sliced chicken thigh poached in the broth 4 min, plus 1 egg soft-boiled 6.5 min and halved. VEG: 50 g bok choy and 30 g sweet corn, last 90 seconds. NOODLES: cook separately 3 min in plain water, drain — the broth stays rich, never starchy. ASSEMBLE: noodles, broth, chicken, egg, corn; top with 1 tbsp chili oil, spring onion, sesame seeds, lime squeeze. VARIATIONS: (1) miso butter — 1 tbsp miso + 10 g butter off the heat; (2) curry coconut — swap 200 ml water for coconut milk + 1 tsp curry powder. TIPS: never boil sesame oil; salt last; eat within 5 min before noodles drink the broth."


def write_entry() -> str:
    """Write ENTRY_TEXT to the output dir; return the path."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT + "\n")
    return out_path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
