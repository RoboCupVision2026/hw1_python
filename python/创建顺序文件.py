import os
import random

if not os.path.exists("img"):
    os.mkdir("img")
else:
    for name in os.listdir("img"):
        os.remove("img/" + name)

chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
names = []

while len(names) < 100:
    name = ""
    for i in range(4):
        name = name + random.choice(chars)
    name = name + ".png"
    if name not in names:
        names.append(name)

for name in names:
    f = open("img/" + name, "w")
    f.close()
