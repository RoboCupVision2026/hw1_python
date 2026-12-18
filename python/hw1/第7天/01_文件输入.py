import random
from statistics import median

with open("nums.txt", "w") as f:
    for i in range(10):
        row = [str(random.randint(1, 100)) for j in range(3)]
        f.write(",".join(row) + "\n")

col = []
with open("nums.txt") as f:
    for line in f:
        col.append(int(line.split(",")[1]))

print("最大值：", max(col))
print("最小值：", min(col))
print("平均值：", sum(col) / len(col))
print("中位数：", median(col))
