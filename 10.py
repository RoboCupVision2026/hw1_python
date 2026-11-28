import os
import random
img_dir = "img"
files = os.listdir(img_dir)
selected_files = random.sample(files, 50)
for i,f in enumerate(selected_files):
    os.rename(os.path.join(img_dir, f), os.path.join(img_dir, f[:-4]+".jpg"))