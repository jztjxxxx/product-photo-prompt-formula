#!/usr/bin/env python3
"""Write the product-photo prompt formula to the requested output path.

The entry is a fill-in prompt template (swap the bracketed slots) plus one
filled example, for turning any small product into a studio-quality
e-commerce photo. The competition gate requires 1-780 UTF-8 characters and
the brief asks for under 120 words, so the text is validated before writing.
"""
import os
import sys

TEXT = """FORMULA: swap [brackets] only.
Studio e-commerce photo of [PRODUCT: one item], [FINISH: material+color], show hero [DETAIL: texture/label], on [SURFACE: pale oak], [BACKDROP: seamless warm-white], [PROPS: none/one max], [LIGHT: big softbox 45° left, fill right, soft shadow, 5500K], [ANGLE: eye-level, 15° top-down], [LENS: 85mm, f/8, sharp], [FRAMING: centered, fills 70%, 1:1, copy space above], [STYLE: warm photoreal premium, true colors]; no text/hands/clutter/glare/warped logo/shape.
EXAMPLE: Speckled cream stoneware mug, ribbed texture, steam, on pale oak, seamless warm-white, no props, big softbox 45° left, soft shadow, eye-level 15° top-down, 85mm f/8 sharp, centered, 70% fill, 1:1, warm photoreal premium, true colors; no text/hands/clutter/glare/warping.
"""


def validate(text):
    """Check the entry fits the gate: 1-780 characters, under 120 words."""
    chars = len(text)
    words = len(text.split())
    if not 1 <= chars <= 780:
        raise SystemExit(f"entry must be 1-780 characters, got {chars}")
    if words >= 120:
        raise SystemExit(f"entry must be under 120 words, got {words}")
    return chars, words


USAGE = "usage: main.py [output-path]  (default: $OUTPUT or /output/entry.txt)"


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv and argv[0] in ("-h", "--help"):
        print(USAGE)
        return 0
    validate(TEXT)
    out = argv[0] if argv else os.environ.get("OUTPUT") or "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    # Write via a sibling temp file, then rename, so a reader never sees a
    # half-written entry; fall back to a direct write if rename is refused.
    tmp = out + ".tmp"
    try:
        with open(tmp, "w", encoding="utf-8", newline="\n") as f:
            f.write(TEXT)
        os.chmod(tmp, 0o644)
        os.replace(tmp, out)
    except OSError:
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            f.write(TEXT)
        os.chmod(out, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
