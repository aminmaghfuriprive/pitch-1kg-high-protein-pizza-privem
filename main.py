"""Entry for the make.fun bounty "Pitch the 1 kg High-Protein Pizza".

Writes one short pitch (415 characters, within the 1-600 gate) to
/output/entry.txt. Python 3.13 stdlib only, deterministic: no randomness,
no clock, no network, no input files.
"""

import os

PITCH = "One kilo. 179 g of protein. Still pizza. Knead 200 g bread flour and a teaspoon of baking powder with 200 g fat-free Greek yoghurt — no yeast, five minutes. Spread 80 g tomato sauce, scatter 150 g reduced-fat mozzarella, then 300 g grilled chicken, 20 g parmesan and 50 g halved cherry tomatoes. Twelve minutes at 250°C: crisp base, bubbling cheese, juicy chicken. Slice it, share it — the chicken does the talking."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
