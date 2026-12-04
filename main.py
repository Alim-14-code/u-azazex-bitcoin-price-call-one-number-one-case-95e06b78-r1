#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case — writes the forecast to /output/entry.txt.
Target hour: 21:00 WIB (14:00 UTC), 5 Dec 2026."""
import os
ENTRY = "Bitcoin: $54,900 at 21:00 WIB, 5 Dec 2026. After an 11.6% flush to ~$52,650, forced selling is exhausted, so dip buyers and short-covering lift price partway back toward the $55,000 shelf, but weak momentum caps it under $56,000. Risk: a break of $52,000 opens a leg to $50,500."
def main():
    assert 1 <= len(ENTRY) <= 280, "entry text outside the 1-280 character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
if __name__ == "__main__":
    main()
