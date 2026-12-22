from pathlib import Path
import random
def main():
    image_dir = Path(__file__).resolve().with_name("img")
    png_files = list(image_dir.glob("*.png"))
    if len(png_files) < 50:
        raise RuntimeError("img 目录中的 PNG 文件不足 50 个，请先运行第四题程序。")
    selected_files = random.sample(png_files, 50)
    for file_path in selected_files:
        target_path = file_path.with_suffix(".jpg")
        if target_path.exists():
            raise FileExistsError(f"目标文件已存在，未覆盖：{target_path}")
        file_path.rename(target_path)
    print("已随机将 50 个 PNG 文件改名为 JPG 文件。")
if __name__ == "__main__":
    main()
