#!/usr/bin/env python3
# Entry: miso + toasted sesame oil broth upgrade for instant noodles.
"""One Packet, One Genius Upgrade: writes the best noodle upgrade to /output/entry.txt."""

import os

def main():
    os.makedirs("/output", exist_ok=True)
    entry = (
        "Whisk thick white miso into the steaming broth where it dissolves nutty and deep, finish with toasted sesame oil so every bowl is richly savory."
    )
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)

if __name__ == "__main__":
    main()
