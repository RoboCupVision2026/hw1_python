"""文件改名（原题第5题）。

在第4题生成的 img 目录中，随机选择 50 个 .png 文件，改为 .jpg 后缀。
"""

import random
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
IMG_DIR = BASE_DIR / "img"
RENAME_COUNT = 50


def main():
    if not IMG_DIR.exists():
        print("未找到 img 目录，请先运行 09_create_img_files.py。")
        return

    png_files = sorted(IMG_DIR.glob("*.png"))
    if len(png_files) < RENAME_COUNT:
        print("img 目录中的 .png 文件不足 50 个，请先运行 "
              "09_create_img_files.py。")
        return

    candidates = [
        path for path in png_files
        if not path.with_suffix(".jpg").exists()
    ]
    if len(candidates) < RENAME_COUNT:
        print("可改名的 .png 文件不足 50 个，请重新运行 "
              "09_create_img_files.py 后再试。")
        return

    selected = random.sample(candidates, RENAME_COUNT)
    for path in selected:
        path.rename(path.with_suffix(".jpg"))

    print(f"已从 {len(png_files)} 个 .png 文件中随机选择 50 个，"
          "并将它们改为 .jpg 后缀。")


if __name__ == "__main__":
    main()
