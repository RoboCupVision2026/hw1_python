from pathlib import Path

img = Path(__file__).with_name("img")
img.mkdir(exist_ok=True)

for i in range(100):
    path = img / f"X{i // 10}G{i % 10}.png"
    jpg = path.with_suffix(".jpg")
    if path.exists():
        continue
    # 再做一遍时，把上一轮改名的空文件恢复成 png。
    if jpg.is_file() and jpg.stat().st_size == 0:
        jpg.rename(path)
    else:
        path.touch()
