import os

LINE = "Just one more dependency \u2014 a three-line helper that re-exports the twelve abandoned packages my entire project secretly runs on."

assert LINE.strip(), "line must not be blank"
assert 1 <= len(LINE) <= 200, f"line out of gate range: {len(LINE)} chars"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
