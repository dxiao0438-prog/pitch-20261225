import os

EXCHANGE = """TankSlope. Nightly cooling-curve audit for dairy bulk tanks: flags a fouled condenser or failing compressor from existing temperature logs, days before milk warms past the pickup limit.
Price: $59 per tank per month, first month free; one saved pickup pays for about a year.
The Investor, 63 out of 100 so far: Do your ten pilot farms already export logger data nightly, or does each one need a tech to pull it first?
I answered: Neither: fouling slows the cooling slope over days, so a weekly CSV or USB export from the tank controller is enough; farmers already pull it for the milk buyer. I flag a tank cooling 25% slower than its own 14-day median at the same fill and ambient temperature. One saved 1,800L pickup at $0.45/L is $810, over a year of fees. Kill rule: under 80% technician-confirmed alerts, I stop.
The Investor, 84 out of 100: Eight hundred and ten dollars is the price of one warm tank, and you priced your fee below it."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(EXCHANGE)


if __name__ == "__main__":
    main()
