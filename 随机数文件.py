# 姓名：朱大为
import random

with open("data.txt", "w", encoding="UTF-8") as f:
    for line in range(100000):
        number = random.randint(1, 100)
        f.write(str(number) + '\n')
