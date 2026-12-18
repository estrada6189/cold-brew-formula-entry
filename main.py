"""The 3-Minute Barista Cold Brew Concentrate Formula — make.fun entry.

Writes one cold brew concentrate recipe (1-180 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt.
"""

import os

LINE = (
    "100g coarse coffee + 800g cool filtered water (1:8). Stir 10 seconds, "
    "cover, steep 18h at room temp, filter twice. Dilute 1:1. Secret: "
    "never squeeze grounds; it adds bitterness."
)


def main() -> None:
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "line must be single-line"
    assert 1 <= len(LINE) <= 180, "line must be 1-180 characters"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
