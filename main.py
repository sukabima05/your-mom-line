"""Your Mom's Most Repeated Line — entry program.

Writes the one line to /output/entry.txt (UTF-8, single line, <=200 chars)
and prints it. The line: the sentence mom has repeated ten thousand times,
word for word, at the dinner table in Bima — she cooked sayur kelor
(moringa soup) since dawn, and you ate instant noodles out. One exact
detail (kelor, the dawn cooking) carries the whole mom: the warning,
the guilt, and the laugh that comes from hearing it at every age.
"""
import os

LINE = "Ibu masak sayur kelor dari subuh, kamu malah makan mi instan di luar."


def validate(line: str) -> str:
    """Gate guard: UTF-8 text, 1-200 characters, exactly one line."""
    if not line or not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 200:
        raise ValueError(f"entry is {len(line)} characters; limit is 200")
    line.encode("utf-8")  # raises if not encodable
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
