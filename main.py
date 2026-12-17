"""Cold brew concentrate recipe entry.

Writes one short recipe (172 characters) to /output/entry.txt.
Deterministic and offline: the same text on every run.
Ratios: 1:8 coffee to water, then diluted 1:1 to serve.
"""

import os

# Salt is the pro secret: a pinch cancels perceived bitterness.
RECIPE = (
    "Stir 100g coarse breadcrumb coffee, 800g filtered water (1:8) and "
    "0.5g salt in a jar; cover 16h at room temp. Strain without "
    "squeezing, dilute 1:1. Salt cancels bitterness."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 180, len(RECIPE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
