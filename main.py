#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — make.fun entry.

Writes one short Bitcoin price forecast for the close of December 6, 2026
(the day after entries close) to /output/entry.txt.

Stdlib only. The entry text is fixed: the forecast is a judgement call made
at build time from the market on December 3, 2026 (BTC crashed ~10% to
$50,855 on the US quantum-encryption warning, then bounced to ~$53,300,
with record spot ETF outflows capping the bounce under the broken $55,150
support), so the program simply emits that text deterministically.
"""

import os

ENTRY = (
    "Bitcoin closes December 6 at $54,800. It crashed 10% to $50,855 on "
    "December 3 on the US quantum-encryption warning, then the low was "
    "bought back to $53,300. Record ETF outflows cap the bounce under the "
    "broken $55,150 support. A close under $50,700 kills this call."
)


def main() -> None:
    # The gate requires 1 to 280 characters of UTF-8 text.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars"
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
