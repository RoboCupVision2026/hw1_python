import os
import random
import string

i = int(input("请输入要创建的文件个数:"))
j = int(input("请输入每个文件的行数:"))

os.makedirs("test2", exist_ok=True)

for num in range(1, i + 1):
    file_name = "test2/file" + str(num) + ".txt"
    f = open(file_name, "w")
    for line_num in range(j):
        row = ""
        for k in range(10):
            row = row + random.choice(string.ascii_letters)
        f.write(row +"\n")
    f.close()

print("文件创建完毕")

files = os.listdir("test2")
for name in files:
    old_path = "test2/" + name
    new_name = name.replace(".txt", "-python.txt")
    new_path = "test2/" + new_name
    os.rename(old_path, new_path)

print("文件名修改完毕")
    

new_files = os.listdir("test2")
for name in new_files:
    path = "test2/" +name

    f = open(path, "r")
    lines = f.readlines()
    f.close()

    f = open(path, "w")
    for line in lines:
        new_line = line.strip() + "-python\n"
        f.write(new_line)
    f.close()

print("文件内容修改完毕")
