import os
import random

i = int(input())
j = int(input())

if not os.path.exists("test"):
    os.mkdir("test")
else:
    for name in os.listdir("test"):
        os.remove(os.path.join("test", name))

chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"

for k in range(1, i + 1):
    file_name = os.path.join("test", "file_" + str(k) + ".txt")
    with open(file_name, "w") as f:
        for line_idx in range(j):
            line = ""
            for m in range(10):
                line = line + random.choice(chars)
            f.write(line + "\n")

all_files = os.listdir("test")
for old_name in all_files:
    new_name = old_name.replace(".txt", "-python.txt")
    old_path = os.path.join("test", old_name)
    new_path = os.path.join("test", new_name)
    os.rename(old_path, new_path)
    with open(new_path, "r") as f:
        lines = f.readlines()
    with open(new_path, "w") as f:
        for line in lines:
            f.write(line.strip() + "-python\n")
