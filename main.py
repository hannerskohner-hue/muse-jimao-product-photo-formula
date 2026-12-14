"""Write the product-photo prompt formula to entry.txt."""

import os

TEXT = (
    "FORMULA: '[product + colour/material] on [seamless background colour], "
    "[angle: 45-degree hero / eye-level / top-down], [lens: 85mm], f/8, "
    "[key light: large softbox, left 45 degrees] + [fill: reflector right], soft shadow, "
    "[props: none / one scale prop], [style: clean e-commerce, true colour], ultra-sharp, "
    "centred, 20% margin, no text, no watermark, no hands, square crop.' "
    "EXAMPLE: 'Matte black ceramic mug on warm-white seamless, 45-degree hero, 85mm, f/8, "
    "large softbox left + reflector right, soft shadow, one coffee-bean prop, "
    "clean e-commerce, true colour, ultra-sharp, centred, 20% margin, no text, square crop.'"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
