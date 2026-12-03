#!/usr/bin/env python3
"""One Emoji for Your Wallet Today.

Writes exactly one emoji to /output/entry.txt: the one emoji that best
shows what the entrant's wallet looks like today.

Chosen entry: U+1F4B8 MONEY WITH WINGS.
"""

import os

# U+1F4B8 MONEY WITH WINGS: the money is flying out of the wallet.
ENTRY = "\U0001F4B8"


def main() -> None:
    # Self-check the gate before writing: exactly one character, not
    # whitespace, inside the 1-280 character window the scorer allows.
    assert len(ENTRY) == 1, "entry must be exactly one character"
    assert not ENTRY.isspace(), "entry must not be only whitespace"
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the file holds exactly one emoji and nothing else.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
