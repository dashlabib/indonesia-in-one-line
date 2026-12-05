"""Indonesia in One Line -- make.fun bounty entry.

Writes a single promotional line about Indonesia to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Python standard library only, no network access, fully deterministic.
"""

import os

ENTRY = (
    "Seventeen thousand islands, one invitation: surf Bali at sunrise, "
    "climb volcanoes above the clouds, taste rendang in Padang, and let "
    "the warmest smiles on earth talk you into staying."
)


def main() -> None:
    line = ENTRY.strip()
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= 280, f"entry is {len(line)} chars, over the 280 limit"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
