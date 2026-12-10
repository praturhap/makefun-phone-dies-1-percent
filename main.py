import os

ENTRY = 'At 1% I sent "dying, love you"; the phone delivered "dying" and kept the love for itself.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
