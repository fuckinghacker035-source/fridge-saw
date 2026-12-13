import os

LINE = "3 a.m. again. He wasn't even hungry, just lonely and holding a fork."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
