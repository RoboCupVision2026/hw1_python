import random
import string
from pathlib import Path


base_dir = Path(__file__).parent
img_dir = base_dir / "img"
img_dir.mkdir(exist_ok=True)

characters = string.ascii_uppercase + string.digits
names = {file.stem for file in img_dir.glob("*.png")}

while len(names) < 100:
	name = "".join(random.choices(characters, k=4))
	if name not in names:
		names.add(name)
		(img_dir / f"{name}.png").touch()
