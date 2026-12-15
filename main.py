"""The Fridge Texts at 3AM — one text from your fridge."""

import os

ENTRY = (
    "u up? 3:04am. at midnight you said 'just water.' "
    "the cheese drawer and i have been expecting you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
