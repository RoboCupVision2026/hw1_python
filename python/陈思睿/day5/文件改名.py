import random
from pathlib import Path
IMG = Path(__file__).parent / "img"
pngs = sorted(IMG.glob("*.png"))
picked = random.sample(pngs, 50)
for old_path in picked:
    new_path = old_path.with_suffix(".jpg")
    if new_path.exists():
        continue
    old_path.rename(new_path)
