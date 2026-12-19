import random
from pathlib import Path

n = int(input("文件个数："))
m = int(input("每个文件的行数："))
folder = Path("test")
folder.mkdir(exist_ok=True)

created = set()
i = 0
while len(created) < n:
    i += 1
    path = folder / f"{i}.txt"
    if path.exists() or (folder / f"{i}.txt-python").exists():
        continue
    with path.open("x") as f:
        for j in range(m):
            line = "".join(chr(random.randint(32, 126)) for k in range(20))
            f.write(line + "\n")
    created.add(path)

for path in folder.iterdir():
    if path not in created:
        continue
    lines = path.read_text().splitlines()
    with path.open("w") as f:
        for line in lines:
            f.write(line + "-python\n")
    path.rename(folder / (path.name + "-python"))
