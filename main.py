import os

# Entry for make.fun: One sentence that makes a stranger smile.
# Writes exactly one line — the entry — to /output/entry.txt.
LINE = "The barista spelled your name wrong on the cup again — but somewhere, a stranger is having a better day just because you held the door for them this morning."
# 157 characters — inside the 280 character maximum. One sentence, no trailing newline.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
