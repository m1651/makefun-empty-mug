"""Empty Mug, 3 PM: The Refill Text.

Writes one witty text message from an empty desk coffee mug
begging its owner for an afternoon refill.
"""

import os

LINE = (
    "3 PM. Empty since the 10 AM standup. The water bottle's smug, "
    "a tea bag is auditioning for my job. Refill me or I become a pen holder."
)


def main() -> None:
    assert 1 <= len(LINE) <= 159, f"LINE must be 1-159 chars, got {len(LINE)}"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
