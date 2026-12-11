"""Write the one-line 3-ingredient recipe to /output/entry.txt."""

import os

LINE = (
    "Brown 4 tbsp butter till nutty-amber; toss 8 oz spaghetti with "
    "1 cup finely grated Parmesan off heat, splashing pasta water till "
    "glossy, silky, restaurant-rich."
)


def main() -> None:
    assert "\n" not in LINE and 1 <= len(LINE) <= 160 and LINE.strip()
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
