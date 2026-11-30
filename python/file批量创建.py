import os
import random
import string

# 创建test文件夹
if not os.path.exists("test"): # 判断文件夹是否存在
    os.mkdir("test")

i = int(input("请输入要创建的文件数量："))
ascii_chars = string.printable

for n in range(i):
    new_name = f"{n}-python.txt" # 文件名带 -python
    file_path = os.path.join("test", new_name) # 拼接路径：test/0-python.txt
    # 随机字符串，内容末尾加上 -python
    rand_line = ''.join(random.choice(ascii_chars) for _ in range(15)) + "-python"
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(rand_line + "\n")

print(f"已在test目录生成{i}个文件，文件名和内容末尾都添加了-python")
