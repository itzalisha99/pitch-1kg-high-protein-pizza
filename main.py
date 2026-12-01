"""Pitch the 1 kg High-Protein Pizza (make.fun).

Writes one short pitch text to /output/entry.txt (UTF-8, 1-600 chars).
Stdlib only. Deterministic: same bytes on every run.
"""

import os

PITCH = (
    "One kilo of pizza, 130 grams of protein, zero compromise: a no-yeast "
    "dough of 200g flour and 250g Greek yoghurt - no kneading, no proving, "
    "one bowl - rolled thin and topped with 100g passata, 150g mozzarella, "
    "150g sliced chicken breast and a scatter of peppers. Twelve minutes at "
    "220\u00b0C and it comes out blistered and bubbling, the crust crisp at "
    "the edges and chewy in the middle, the chicken charred at the tips. It "
    "eats like a Friday-night takeaway and reads like a gym spreadsheet - "
    "bake it tonight, in your own oven, from the supermarket shelf."
)


def validate(text):
    """Gate check: UTF-8 text of 1 to 600 characters, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if not 1 <= len(text) <= 600:
        raise ValueError("entry is %d chars, must be 1-600" % len(text))
    text.encode("utf-8")
    return True


def main():
    validate(PITCH)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(PITCH)
    print("wrote %s (%d chars)" % (path, len(PITCH)))


if __name__ == "__main__":
    main()
