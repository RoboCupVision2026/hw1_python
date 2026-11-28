import random
f = open("data2.txt", "w")
for i in range(10):
    row_data = []
    for j in range(3):
        row_data.append(str(random.randint(0, 100)))

    line_str = ",".join(row_data) + "\n"
    f.write(line_str)
f.close()

f = open("data2.txt", "r")
col2 = []
for line in f:
    parts = line.strip().split(",")
    col2.append(int(parts[1]))
f.close()

col2.sort()

max_val = max(col2)
min_val = min(col2)
average = sum(col2) / len(col2)
median = (col2[4] +col2[5]) / 2

print("第二列的数据为:", col2)
print("最大值:", max_val)
print("最小值:", min_val)
print("平均值:", average)
print("中位数:", median)
