#!/usr/bin/env python3
"""Write the product-photo prompt formula to the requested output path."""
import os
import sys

TEXT = """FORMULA: swap [brackets] only.
Studio e-commerce photo of [PRODUCT: one item], [FINISH: material+color], show hero [DETAIL: texture/label], on [SURFACE: pale oak], [BACKDROP: seamless warm-white], [PROPS: none/one max], [LIGHT: big softbox 45° left, fill right, soft shadow, 5500K], [ANGLE: eye-level, 15° top-down], [LENS: 85mm, f/8, sharp], [FRAMING: centered, fills 70%, 1:1, copy space above], [STYLE: warm photoreal premium, true colors]; no text/hands/clutter/glare/warped logo/shape.
EXAMPLE: Speckled cream stoneware mug, ribbed texture, steam, on pale oak, seamless warm-white, no props, big softbox 45° left, soft shadow, eye-level 15° top-down, 85mm f/8 sharp, centered, 70% fill, 1:1, warm photoreal premium, true colors; no text/hands/clutter/glare/warping.
"""


def main():
    if len(sys.argv) > 1:
        out = sys.argv[1]
    else:
        out = os.environ.get("OUTPUT") or "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    os.chmod(out, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
