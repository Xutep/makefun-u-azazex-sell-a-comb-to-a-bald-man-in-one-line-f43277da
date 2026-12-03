"""Sell a Comb to a Bald Man in One Line — entry program.

Writes a single deterministic sales line (1-199 chars) to /output/entry.txt.
Stdlib only. No input, no network, no randomness.
"""

import os

# The line: a dead-straight pitch for an umbrella to a fish — the buyer who
# least needs one, since a fish already lives in water. It names the thing,
# gives a price, and the laugh lands in the last few words.
LINE = "Umbrella for fish, just $4.99 \u2014 because even the wettest deserve to stay dry."


def main() -> None:
    if not 1 <= len(LINE) <= 199:
        raise ValueError(f"entry line must be 1-199 chars, got {len(LINE)}")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
