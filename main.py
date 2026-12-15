"""Write the 5 A.M. alarm-clock text to /output/entry.txt."""

import os

LINE = (
    "Good morning! The coffee maker and I voted at 4:59, "
    "and regrettably for you, it was unanimous."
)


def main() -> None:
    text = LINE + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()
