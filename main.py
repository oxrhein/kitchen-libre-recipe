"""Write the inspired-by Libre kitchen perfume recipe to entry.txt.

One small 15 g bottle: every ingredient weighed in grams on a
kitchen scale, top / heart / base notes, simple mixing and
maceration steps, and one patch-test safety note. An original
inspired-by blend, not the proprietary formula. The oils total
3.00 g in 12.00 g alcohol, a simple 20% blend a beginner can weigh.
"""

import os

ENTRY = """Libre at the Kitchen Table
One 15 g bottle, inspired-by only, not the proprietary formula.
Top: lavender oil 0.45 g, mandarin oil 0.35 g, blackcurrant bud absolute 0.10 g, petitgrain oil 0.20 g.
Heart: lavender oil 0.30 g, orange blossom absolute 0.35 g, jasmine absolute 0.25 g.
Base: musk accord 0.45 g, vanilla absolute 0.25 g, cedarwood oil 0.20 g, ambergris accord 0.10 g.
Weigh the base, heart, then top oils into a clean 15 ml spray bottle on a tared kitchen scale. Add 12.00 g perfumer's alcohol, cap, and shake 30 seconds. Macerate 14 days in a dark cupboard, shaking once a day for the first week, then rest 2 days before first spray.
Patch test: dab a drop inside your elbow, wait 24 hours, and do not use it if skin itches or reddens."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    with open(path, encoding="utf-8") as handle:
        assert handle.read() == ENTRY + "\n"


if __name__ == "__main__":
    main()
