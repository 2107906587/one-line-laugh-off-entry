import os
line = "I entered 3,425 bounties to win $2 — at this rate, I'll be rich by the year 3025."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
os.makedirs("output", exist_ok=True)
with open("output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
print(line)
