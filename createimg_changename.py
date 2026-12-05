from pathlib import Path
import string
import random

#创建img
current_dir=Path(__file__).parent
img_dir=current_dir/"img"
img_dir.mkdir(exist_ok=True)

characters=string.ascii_letters+string.digits
file_names=set()
while len(file_names)<100:
    file_name="".join(random.choices(characters,k=4))+".png"
    file_names.add(file_name)

for file_name in file_names:
    (img_dir/file_name).touch()

#修改名字
img_dir=Path(__file__).parent/"img"
png_files=list(img_dir.glob("*.png"))
files_rename=random.sample(png_files,50)
for file_path in files_rename:
    new_path=file_path.with_suffix(".jpg")
    file_path.rename(new_path)