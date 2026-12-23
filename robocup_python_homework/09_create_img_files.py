"""创建顺序文件（原题第4题）。

在当前 .py 文件目录新建 img 目录，里面包含 100 个文件名各不相同的文件，
文件名采用 X4G5.png 的形式。
"""

import random
import string
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
IMG_DIR = BASE_DIR / "img"
FILE_COUNT = 100


def main():
    # 每次运行都保证 img 中是本题需要的 100 个文件。
    if IMG_DIR.exists():
        for old_file in IMG_DIR.iterdir():
            if old_file.is_file():
                old_file.unlink()
    else:
        IMG_DIR.mkdir(parents=True)

    file_names = set()
    while len(file_names) < FILE_COUNT:
        name = (
            random.choice(string.ascii_uppercase)
            + random.choice(string.digits)
            + random.choice(string.ascii_uppercase)
            + random.choice(string.digits)
            + ".png"
        )
        file_names.add(name)

    for name in sorted(file_names):
        (IMG_DIR / name).touch()

    examples = ", ".join(sorted(file_names)[:5])
    print(f"已在 {IMG_DIR.name} 目录中创建 {FILE_COUNT} 个文件。")
    print(f"文件名示例：{examples}")


if __name__ == "__main__":
    main()
