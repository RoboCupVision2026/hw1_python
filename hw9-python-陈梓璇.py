import os
os.makedirs("img", exist_ok=True)
for i in range(100):
    filename = "img/" + str(i) + ".png"
    f = open(filename, "w")
    f.close()
