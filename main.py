"""ETH Tomorrow: Sharpest Price Call Wins — make.fun entry.

Writes one committed ETH call for 9 December 2026 to
entry.txt in MAKEFUN_OUTPUT_DIR (the grader mounts it at
/output). The call is derived from the tape at build time
(2026-12-09 10:15 UTC, Kraken ETH/USD): Dec 9 flushed to
$1,401.45, held the $1,400 long-liquidation cluster, and
reclaimed $1,428, with live price $1,438.54. The FOMC
25bp hike at 19:00 UTC is ~95% priced and futures imply
4.71% for Sep 2027 against September's 4.1% end-2027 dot
median, so a hike with dots held at 4.1% squeezes shorts
toward the $1,490 short-liquidation cluster. The call
dies on a trade below the Dec 9 low.
"""

import math
import os
from pathlib import Path

# Tape snapshot, Kraken ETH/USD (UTC).
DEC9_LOW = 1401.45
DEC9_OPEN = 1428.38
DEC9_HIGH = 1445.83
LIVE_PRICE = 1438.54
SHORT_CLUSTER = 1490

TARGET = SHORT_CLUSTER               # $1,490: short-liquidation cluster
FLUSH_LEVEL = 1400                   # $1,400: long-liquidation cluster held
RECLAIM = math.floor(DEC9_OPEN)      # $1,428: Dec 9 open reclaimed
INVALIDATION = math.floor(DEC9_LOW)  # $1,401: trade below it kills the call

TEXT = (
    f"ETH rallies to ${TARGET:,} on Dec 9: ETH flushed to "
    f"${INVALIDATION:,}, held ${FLUSH_LEVEL:,}, and reclaimed "
    f"${RECLAIM:,}, so the Fed's 19:00 UTC 25bp hike with 2027 "
    f"dots held at 4.1% squeezes shorts into ${TARGET:,}. "
    f"A trade below ${INVALIDATION:,} kills this call."
)


def main() -> None:
    # Gate self-checks: the sealed scorer takes UTF-8 text of
    # 1-240 characters, not only whitespace. The call must also
    # stay internally consistent: a bullish squeeze target
    # above the live price and an invalidation below it, so
    # reaching the invalidation genuinely proves the call
    # wrong, with both levels inside the brief's bands
    # (target within ~6% above live, invalidation within
    # ~4% below live).
    assert 1 <= len(TEXT) <= 240
    assert TEXT.strip() and TEXT.count(".") >= 1
    assert INVALIDATION < LIVE_PRICE < TARGET
    assert INVALIDATION == math.floor(DEC9_LOW)
    assert RECLAIM == math.floor(DEC9_OPEN)
    assert TARGET == SHORT_CLUSTER
    assert (TARGET - LIVE_PRICE) / LIVE_PRICE < 0.06
    assert (LIVE_PRICE - INVALIDATION) / LIVE_PRICE < 0.04
    assert f"${TARGET:,}" in TEXT and f"${INVALIDATION:,}" in TEXT
    assert "19:00 UTC" in TEXT and "25bp" in TEXT
    assert "2027 dots" in TEXT and "4.1%" in TEXT
    assert "Dec 9" in TEXT
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
