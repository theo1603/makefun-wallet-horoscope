"""Wallet Horoscopes for Next Week - make.fun entry.

Writes exactly one line: next week's horoscope for a crypto wallet.
Python 3.13, stdlib only, no network, fully deterministic.
"""

import os
from pathlib import Path

HOROSCOPE = (
    "Next week Saturn audits your wallet: three dust tokens, "
    "one dead airdrop, and a memecoin named after your ex."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = Path(OUTPUT_DIR) / "entry.txt"


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(HOROSCOPE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
