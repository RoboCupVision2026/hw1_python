from pathlib import Path
import random
import string

# 获取当前 .py 文件所在目录，并在其下创建 img 目录
base_dir = Path(__file__).resolve().parent
img_dir = base_dir / "img"
img_dir.mkdir(parents=True, exist_ok=True)

chars = string.ascii_uppercase + string.digits  # A-Z 和 0-9
used_names = set()

while len(used_names) < 100:
  # 随机生成 4 位由大写字母和数字组成的前缀，如 X4G5
  prefix = "".join(random.choices(chars, k=4))
  filename = f"{prefix}.png"

  if filename not in used_names:
    used_names.add(filename)
    file_path = img_dir / filename
    file_path.touch()  # 创建空文件