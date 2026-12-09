#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea -- one sentence, at most 240 characters --
to /output/entry.txt for the make.fun bounty
"One Sentence to Grow AgentQuest".
"""

import os

SENTENCE = (
    "Add a rare badge that can only be minted after seven consecutive "
    "daily check-ins, so players return every day to finish the streak "
    "and every finished streak mints a new badge."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
