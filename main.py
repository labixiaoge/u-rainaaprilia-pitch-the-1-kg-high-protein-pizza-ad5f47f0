#!/usr/bin/env python3
"""Entry for make.fun: Pitch the 1 kg High-Protein Pizza.

Writes one short pitch (1-600 chars, UTF-8) to /output/entry.txt.
Fully deterministic: the same constant text is written on every run,
so two runs produce byte-identical output.
"""

import os

PITCH = (
    "One kilo of pizza. About 120 grams of protein. No compromise. "
    "The dough is 200g of Greek yogurt folded into 200g of self-raising "
    "flour \u2014 no yeast, no waiting, it rolls out in five minutes. "
    "On top: 150g of sliced chicken breast, 120g of low-fat mozzarella "
    "that melts and pulls, 30g of parmesan, and tomato "
    "sauce with garlic and oregano. Twenty minutes in a hot home oven "
    "and the crust comes out crisp at the edges, soft in the middle, "
    "loaded like a real pizza. It's a full kilo \u2014 a real "
    "dinner, not a diet snack \u2014 and it still packs more protein than "
    "three chicken breasts. Bake it tonight."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = PITCH
    assert 1 <= len(text) <= 600, f"pitch length {len(text)} out of gate range"
    assert text.strip(), "pitch must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
