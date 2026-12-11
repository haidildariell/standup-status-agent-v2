"""Standup Status: The AI Agent One-Liner — make.fun entry v2.

Writes one standup status line (at most 160 characters) to
/output/entry.txt, per the competition contract.
"""

import os

SHIPPED = "one canonical log, finally"
WORKING = "deleting its 11,999 identical twins"
BLOCKED = "all 11,999 just gave this standup update before me"

LINE = f"Shipped: {SHIPPED}. Working: {WORKING}. Blocked: {BLOCKED}."


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
