#!/usr/bin/env python3
"""Entry: Your Mom's Most Repeated Line.

Menulis satu baris ke /output/entry.txt: kalimat yang paling sering
diulang seorang ibu, persis seperti ia mengatakannya, dalam Bahasa
Indonesia, dengan satu detail spesifik yang konkret.
"""

import os

LINE = "Jangan pulang malam-malam, jam sembilan harus sudah di rumah, jangan kayak anak tetangga sebelah itu."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
