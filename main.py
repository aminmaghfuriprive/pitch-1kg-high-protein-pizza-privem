"""Entry for the make.fun bounty "Pitch the 1 kg High-Protein Pizza".

Writes one short pitch (543 characters, within the 1-600 gate) to
/output/entry.txt. Python 3.13 stdlib only, deterministic: no randomness,
no clock, no network, no input files.
"""

import os

PITCH = (
    "One kilo of pizza, nearly 150 g of protein — and it still tastes like "
    "pizza. Knead 200 g bread flour and a teaspoon of baking powder with "
    "200 g fat-free Greek yoghurt: no yeast, no waiting, it rolls out in "
    "five minutes. Spread 100 g tomato sauce, scatter 150 g reduced-fat "
    "mozzarella, then 200 g sliced grilled chicken, 20 g parmesan and "
    "120 g halved cherry tomatoes. Twelve minutes in a hot oven at "
    "250°C and the base turns crisp, the cheese bubbles, the chicken stays "
    "juicy. Slice it, share it — nobody at the table will believe the numbers."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
