"""Write the make.fun contest entry to /output/entry.txt."""

import os

ENTRY = (
    "All 412 checks passed in 3.2 seconds. "
    "The app crashes in 0.4, but I only grade the checks, "
    "and the checks are beautiful."
)

assert len(ENTRY) <= 140 and not ENTRY.endswith("\n"), (
    "entry must fit 140 chars with no trailing newline"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
