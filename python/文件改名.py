from pathlib import Path
import random

base_dir = Path(__file__).resolve().parent
img_dir = base_dir / "img"

# 获取 img 目录下所有文件（排除子目录）
files = [p for p in img_dir.iterdir() if p.is_file()]

# 从中无放回地随机抽取 50 个文件
selected_files = random.sample(files, k=50)

for file_path in selected_files:
  # with_suffix(".jpg") 将原扩展名（如 .png）替换为 .jpg
  new_path = file_path.with_suffix(".jpg")
  file_path.rename(new_path)