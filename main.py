import os
line = "2 AM again: you stare into me like I hid a new life behind the pickles. I only have leftovers and your 2019 ketchup."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
