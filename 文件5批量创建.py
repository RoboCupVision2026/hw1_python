# 姓名：朱大为
import random
import string
from pathlib import Path

count = int(input("请输入文件数量："))
rows = int(input("请输入每个文件的行数："))
if count <= 0 or rows <= 0:
    raise SystemExit("文件数量和行数都必须大于零。")

folder = Path("test")
folder.mkdir(exist_ok=True)
if any(folder.iterdir()):
    raise SystemExit("test 目录中已有文件，请先移走上次结果。")

for i in range(1, count + 1):
    path = folder / f"file{i}.txt"
    with open(path, "w", encoding="utf-8") as f:
        for j in range(rows):
            line = ""
            for k in range(12):
                line += random.choice(string.ascii_letters)
            f.write(line + "\n")

files = list(folder.iterdir())
for path in files:
    with open(path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    with open(path, "w", encoding="utf-8") as f:
        for line in lines:
            f.write(line.rstrip("\n") + "-python\n")
    new_path = folder / (path.stem + "-python.txt")
    path.rename(new_path)
