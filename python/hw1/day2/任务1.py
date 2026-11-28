import random
import os
import string
import statistics
with open("nums.txt","w") as f:
    for i in range(10):
        num=[]
        for j in range(3):
            num.append(str(random.randint(1,2147483647)))
        f.write(",".join(num)+"\n")
col2 = []
with open("nums.txt") as f:
    for line in f:
        col2.append(int(line.split(",")[1]))

print("第二列：", col2)
print("最大值：", max(col2))
print("最小值：", min(col2))
print("平均值：", sum(col2) / len(col2))
print("中位数：", statistics.median(col2))