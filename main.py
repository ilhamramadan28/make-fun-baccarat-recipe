#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe — DIY inspired-by EDP.

Writes one short recipe to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Gate: UTF-8 text, 1-1000 characters. Proportions add up: 90 drops of
fragrance concentrate = 4.5 ml, plus 25.5 ml alcohol 96% = 30 ml EDP at 15%.
"""
import os

RECIPE = """BR540 AT HOME — 30 ml EDP 15%
TOP: saffron CO2 10% 6 drops (0.3 ml), jasmine absolute 10% 16 drops (0.8 ml).
HEART: amberwood 10% 14 drops (0.7 ml), ambergris tincture 3% 10 drops (0.5 ml).
BASE: fir balsam absolute 8 drops (0.4 ml), cedarwood Virginia 12 drops (0.6 ml), ambroxan 10% 16 drops (0.8 ml), oakmoss absolute 10% 4 drops (0.2 ml), ethyl maltol 10% (sugar-cane sweetness) 4 drops (0.2 ml).
Source: perfumery suppliers — buy saffron CO2, ambergris tincture and ambroxan as ready 10% dilutions.
Blend oils in amber glass, swirl, macerate 28 days in the dark, shaking every 3 days. Add 25.5 ml perfumer's alcohol 96%, rest 48 h, chill 24 h, filter.
Ready when the sharp alcohol edge is gone and the saffron-amber spine smells round, about 4 weeks after dilution.
Wear: 2 sprays on pulse points, never rub. Patch-test 24 h first; oakmoss is IFRA-restricted, so keep the dose low. Store in dark glass, cool and dry; alcohol is flammable, work ventilated, no flame."""


def main():
    # Gate self-check: entry must be 1-1000 UTF-8 chars, not only whitespace.
    text = RECIPE.strip()
    assert 1 <= len(text) <= 1000, f"recipe length {len(text)} outside gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
