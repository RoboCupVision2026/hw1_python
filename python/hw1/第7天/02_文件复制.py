import random
import shutil

n = int(input("请输入行数："))
with open("test.txt", "w") as f:
    for i in range(n):
        if i > 0:
            f.write("\n")
        line = "".join(chr(random.randint(32, 126)) for j in range(20))
        f.write(line)

shutil.copyfile("test.txt", "copy_test.txt")
