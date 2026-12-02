"""Entry program for "Standup Alibi Sprint" (make.fun).

Writes the entry line to /output/entry.txt.
"""
import os

LINE = 'Sorry I missed standup — my coffee machine unionised overnight and now demands I attend its own morning meeting first.'

# Guard the competition's limits: one line, under 180 characters.
assert "\n" not in LINE and len(LINE) <= 180, "entry line out of bounds"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
