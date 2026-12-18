"""The Cold-Email Subject Line Formula — entry for make.fun.

Writes the entry to output/entry.txt and prints it.
"""

import os

ENTRY = (
    "Formula: [specific result] + [their bottleneck] + [tiny ask]. "
    "Example: 'Cutting onboarding from 9 days to 4—worth a 12-minute look?' "
    "Specificity earns the open; curiosity earns the click; brevity earns the reply."
)


def main() -> None:
    os.makedirs("output", exist_ok=True)
    with open("output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
