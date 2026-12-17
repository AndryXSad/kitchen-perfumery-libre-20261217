import os

ENTRY = """Lavender Freedom: one 10.00 g bottle inspired by Libre (original blend, not the proprietary formula). You need a 10 ml spray bottle and a 0.01 g scale.
Top: lavender oil 0.20 g, mandarin oil 0.25 g, blackcurrant absolute 0.08 g, petitgrain oil 0.12 g.
Heart: lavender oil 0.15 g, orange blossom absolute 0.20 g, jasmine absolute 0.15 g.
Base: musk oil 0.15 g, vanilla absolute 0.10 g, cedarwood oil 0.05 g, ambergris accord 0.05 g.
Carrier: perfumer's alcohol 8.50 g. Total 10.00 g.
Mix: bottle on scale; weigh in base, heart, then top oils, taring between each. Add alcohol, cap, shake 30 seconds.
Macerate 14 days in a dark cupboard, shaking gently daily for week one; spray from day 14.
Safety: patch-test one spray on your inner wrist, wait 24 hours, and skip it if skin itches or reddens.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
