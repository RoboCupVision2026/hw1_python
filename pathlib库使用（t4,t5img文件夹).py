# 姓名：朱大为
import random
import string
from pathlib import Path

current_dir = Path(__file__).resolve().parent
img_dir = current_dir / "img"
img_dir.mkdir(exist_ok=True)

characters = string.ascii_uppercase + string.digits
file_names = set()

for file in img_dir.iterdir():
    if file.suffix in (".png", ".jpg"):
        if not file.is_file() or file.stat().st_size != 0 or file.stem in file_names:
            raise SystemExit("请检查 img 中是否有非空文件或同名文件。")
        file_names.add(file.stem)

if len(file_names) > 100:
    raise SystemExit("img 中已有超过 100 个练习文件，请先检查目录。")

while len(file_names) < 100:
    random_name = "".join(random.choices(characters, k=4))
    if random_name not in file_names:
        file_names.add(random_name)
        file_path = img_dir / (random_name + ".png")
        file_path.touch()

png_files = list(img_dir.glob("*.png"))
jpg_files = list(img_dir.glob("*.jpg"))
if len(jpg_files) <= 50:
    select_files = random.sample(png_files, 50 - len(jpg_files))
    suffix = ".jpg"
else:
    select_files = random.sample(jpg_files, len(jpg_files) - 50)
    suffix = ".png"

for old_file in select_files:
    new_file = old_file.with_suffix(suffix)
    old_file.rename(new_file)

print("PNG 和 JPG 文件各有 50 个")
