"""Write the one-line entry to /output/entry.txt (stdlib only)."""

import os

ENTRY = (
    "Sorry I'm late \u2014 my kid asked why the sky is blue at the door, "
    "and I refuse to raise a quitter."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
