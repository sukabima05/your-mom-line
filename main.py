"""Your Mom's Most Repeated Line — entry program.

Writes the one line to /output/entry.txt (UTF-8, single line).
The line: the sentence mom has repeated ten thousand times,
word for word, at the dinner table in Bima — she cooked sayur
kelor (moringa soup) since dawn, and you ate instant noodles out.
"""
import os

LINE = "Ibu masak sayur kelor dari subuh, kamu malah makan mi instan di luar."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
