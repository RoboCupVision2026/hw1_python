import random
import statistics

# --------【写入文件】--------
with open("data.txt", "w", encoding="utf-8") as f:
    for _ in range(10):  # 循环10次，生成10行
        row = [random.randint(1, 100) for _ in range(3)] # 一行3个随机整数
        f.write(f"{row[0]},{row[1]},{row[2]}\n") # 逗号分隔，\n换行

# --------【读取文件，提取第二列】--------
col2 = []
with open("data.txt", "r", encoding="utf-8") as f:
    for line in f:   # 直接遍历文件对象，一行一行读（推荐，省内存）
        line = line.strip() # 去掉每行末尾的换行、空格
        if not line:
            continue
        nums = list(map(int, line.split(","))) # 按逗号切分，转成数字
        col2.append(nums[1]) # 第二列，下标1（从0开始）

print("最大值：", max(col2))
print("最小值：", min(col2))
print("平均值：", statistics.mean(col2))
print("中位数：", statistics.median(col2))
