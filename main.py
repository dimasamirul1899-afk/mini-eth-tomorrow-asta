"""Write a fixed, offline ETH forecast for the competition."""

import os
from pathlib import Path

ENTRY = "ETH/USD: $1,280 at the 7 Dec 2026 UTC close. At $1,335, ETH is below Dec 5's $1,357 low; I expect rebounds into $1,357-$1,413 to draw selling from trapped buyers exiting near cost. BTC's break below $50k keeps risk budgets shrinking, so that overhead supply should choke recovery and send ETH through $1,300, where round-number stop selling can extend the move to $1,280. Invalidate on any Binance ETH/USDT 1-hour candle close above $1,429 before the target deadline: reclaiming Dec 5's entire range defeats the failed-rebound thesis."


def main():
    assert 1 <= len(ENTRY) <= 600
    assert ENTRY.strip() and "\n" not in ENTRY and "\r" not in ENTRY
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))
    print(f"Characters: {len(ENTRY)}; words: {len(ENTRY.split())}")


if __name__ == "__main__":
    main()
