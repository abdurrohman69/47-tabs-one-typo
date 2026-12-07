#!/usr/bin/env python3
"""47 Tabs, One Typo — make.fun one-liner entry.

Writes one line: the funniest reason an AI agent can give for
opening 47 browser tabs to fix a single typo.
"""

LINE = "I opened 47 tabs to check if the typo was load-bearing before I touched it."


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
