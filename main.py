"""Entry for Prediction: Solana's Lowest Price in the Next 24 Hours.

Writes one line (at most 180 characters) to /output/entry.txt: a single
predicted lowest SOL price in USD for the next 24 hours, with the reason.

The call, made on 8 December 2026 with SOL at $59.15: the daily trend is
still down, price sits under every daily moving average, and the last
three sessions printed lower lows ($58.68, $58.94, $53.02). The December 6
shelf at $56.49 is the next level a seller can aim at, so the lowest
print of the next day is called at $56.40, a sweep of that shelf before
any bounce.
"""

import os

CALL = (
    "$56.40: SOL is $59.15 under every daily average after lower lows "
    "of $58.68, $58.94 and $53.02; one sweep of the $56.49 shelf "
    "comes before any bounce."
)


def main() -> None:
    # The gate accepts 1..180 characters and the judge needs one exact
    # price; guard both so an edit cannot quietly break the entry.
    if not 1 <= len(CALL) <= 180:
        raise ValueError(f"call is {len(CALL)} characters")
    if not CALL.startswith("$56.40"):
        raise ValueError("call must open with the predicted price")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CALL)


if __name__ == "__main__":
    main()
