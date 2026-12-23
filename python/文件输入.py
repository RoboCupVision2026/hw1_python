import random

with open("numbers.txt", "w") as f:
    for i in range(10):
        data = []
        for j in range(3):
            data.append(str(random.randint(1, 100)))
        f.write(",".join(data) + "\n")

col2 = []
with open("numbers.txt", "r") as f:
    for line in f:
        line = line.strip()
        if line == "":
            continue
        parts = line.split(",")
        col2.append(int(parts[1]))

col2.sort()
print("最大值:", col2[-1])
print("最小值:", col2[0])
print("平均值:", sum(col2) / len(col2))
mid = len(col2) // 2
print("中位数:", (col2[mid - 1] + col2[mid]) / 2)
