import os
import random
files = os.listdir("img")
chosen = random.sample(files, 50)
for name in chosen:
    a = "img/" + name
    new = name[:-4] + ".jpg"
    b = "img/" + new
    os.rename(a, b)
