import random
import statistics
data=[[random.randint(1,100) for _ in range(3)] for _ in range(10)]
with open("matrix.csv", "w") as f:
    for row in data:
        f.write(",".join(map(str,row)) + "\n") #转化为字符串并写入文件

col2=[row[1] for row in data] #提取第二列数据
print(f"maximum: {max(col2)}, minimum: {min(col2)}, mean: {statistics.mean(col2):.2f}, median: {statistics.median(col2)}")