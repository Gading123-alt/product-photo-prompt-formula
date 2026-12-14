#!/usr/bin/env python3
"""Write the product-photo prompt formula entry to entry.txt.

Deterministic, stdlib-only. Output directory comes from the
MAKEFUN_OUTPUT_DIR environment variable, falling back to /output.
"""

import os

ENTRY = """FORMULA (paste-ready; swap only [PRODUCT], 1-2 words — rewrite nothing else):
[STYLE] Clean studio product photo, true-to-life color, label sharp and readable, no warped logo. [PRODUCT: name + material + color]. [LIGHT] Large softbox at 45° left, 5500K, soft shadow falling toward 4 o'clock. [BACKGROUND] Seamless matte warm-white backdrop, pale stone surface, soft horizon line. [ANGLE] 3/4 view, camera 20cm above product, 60cm away. [LENS] 85mm at f/8, product fills 70% of frame, negative space above. No hands, no text, no watermark, no extra props.
EXAMPLE: [PRODUCT] = 30ml amber-glass serum bottle, black dropper cap; amber glass glows against warm white, shadow soft toward 4 o'clock, label crisp, filling 70% of frame.
"""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
