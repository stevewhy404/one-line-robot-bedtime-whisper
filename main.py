#!/usr/bin/env python3
"""One line a robot would whisper to a human child at bedtime.

Writes the single entry line to /output/entry.txt.
"""

import os

LINE = "You kicked the blanket off again, so I tucked it back in \u2014 sleep now, little one, I'll keep watch until the morning light finds you."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
