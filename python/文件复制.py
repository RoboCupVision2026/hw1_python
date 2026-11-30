import random
import string

i = int(input("请输入行数："))
ascii_chars = string.printable  # 所有可打印ASCII字符：数字、字母、符号

# 第一步：生成test.txt
with open("test.txt", "w", encoding="utf-8") as f:
    for _ in range(i):
        # 随机选20个ASCII字符拼成一行
        line = ''.join(random.choice(ascii_chars) for _ in range(20))
        f.write(line + "\n")

# 第二步：文件复制
with open("test.txt", "r", encoding="utf-8") as fr, open("copy_test.txt", "w", encoding="utf-8") as fw:
    fw.write(fr.read()) # fr.read()一次性读出全部内容，直接写入新文件
print("复制完成")
