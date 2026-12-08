#!/usr/bin/env python3
"""One-Line Memecoin Pitch — make.fun entry.

Writes the single entry text (invented coin name + one-sentence pitch)
to /output/entry.txt. Standard library only, no network, no secrets.
"""

import os

ENTRY = "EGGCOIN: One coin buys a dozen eggs, because the dollar is the volatile one."


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text.encode("utf-8")) <= 160, "gate: entry must be 1-160 chars"
    assert "EGGCOIN" in text, "gate: entry must carry the coin name"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
