import random

with open("data.txt", "w", encoding="utf-8") as f:
    for i in range(100_000):
        n = random.randint(1, 100)
        f.write(f"{n}\n")
