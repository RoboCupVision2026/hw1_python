import random
from pathlib import Path

img = Path(__file__).with_name("img")
files = [p for p in img.glob("X[0-9]G[0-9].png") if p.is_file()]
if len(files) != 100:
    raise SystemExit("请先运行 04_创建顺序文件.py")
if any(p.with_suffix(".jpg").exists() for p in files):
    raise SystemExit("img 里已有同名的 jpg 文件，未改名")

for path in random.sample(files, 50):
    path.rename(path.with_suffix(".jpg"))
