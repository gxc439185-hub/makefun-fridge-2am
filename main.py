import os
line = "2 AM again: you stare into me like I hid a new life behind the pickles. I only have leftovers, your 2019 ketchup, and regrets."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
