import os

TEXT = "Sorry, I wasn't asleep: I was buffering the quarterly numbers and my eyelids installed the update without asking."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT.strip())
