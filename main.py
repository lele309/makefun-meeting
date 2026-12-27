import os

TEXT = "I wasn't asleep — I was in power-saving mode while the meeting quietly updated itself into a meeting about the meeting."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT.strip())
