import os

ENTRY = (
    "Overall rating: Needs Improvement. He waters like it is a rumour, "
    "seats me in the dark corner, and calls my holiday drought a surprise performance dip."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
assert 1 <= len(ENTRY) <= 200
print(len(ENTRY))
