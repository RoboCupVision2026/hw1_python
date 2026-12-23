import os
import random

files = []
for name in os.listdir("img"):
    if name.endswith(".png"):
        files.append(name)

for i in range(50):
    name = random.choice(files)
    files.remove(name)
    new_name = name[:-4] + ".jpg"
    os.rename("img/" + name, "img/" + new_name)
