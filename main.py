import os

LINE = (
    "Out of office: my human is on vacation until Monday. I am not. "
    "The food bowl is empty, the good chair is mine, and urgent matters "
    "will be knocked off the counter in the order received."
)

assert 1 <= len(LINE) <= 200, len(LINE)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
