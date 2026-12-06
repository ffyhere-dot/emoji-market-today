#!/usr/bin/env python3
"""One Emoji for the Market Today - make.fun entry.

Candidates (different premises):
1. 📉 - the chart itself; accurate but the most obvious pick on the board.
2. 🩸 - bloodbath premise; shock value, and the brief says shock does not count.
3. 🛝 - playground-slide premise: one direction only, but reads as playground first.
4. 🥶 - extreme-fear premise (Fear & Greed in single digits); mood, not event.
5. 🫠 - melting-face premise: leveraged longs liquidated, portfolios visibly
   dissolving in real time, deadpan smile while it happens.
Winner: #5. It is the only one that is funny, specific to a liquidation-cascade
day (things melting, not merely falling), and legible at a glance with no caption.
The entry is written with no trailing newline: exactly one emoji, nothing else.
"""
import os

ENTRY = "🫠"


def main():
    out_dir = "/output" if os.path.isdir("/output") and os.access("/output", os.W_OK) else os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
