import os

ENTRY = """Frosted Lavender over Dark Woods Kitchen Candle
An original inspired-by blend from the public Mahogany Teakwood notes only, not the proprietary formula.
Makes one 180 ml amber jar, 62 mm wide, about 147 g fill for a sink ledge.
Weigh 122 g soy container wax plus 13 g beeswax (135 g). Fragrance 12 g, about 9% of wax: 4.5 g rich mahogany, 3.5 g black teakwood, 2.5 g dark oak, 1.5 g frosted lavender oils; check supplier limits first. Wick: one pre-tabbed ECO 8 cotton wick, stuck centre.
1. Melt both waxes in a jug in a pan of water to 72C, never over direct flame.
2. Cool to 63C, stir in all 12 g oils for 2 minutes so lavender binds into the woods.
3. Pour slowly at 55C, centre wick with a clothes peg, cool untouched, lid after 24 hours.
Cure 12 days. Safety: trim wick to 5 mm before every burn, keep jar on a heatproof saucer away from towels, never leave lit unattended, stop with 10 mm wax left.
"""

def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
