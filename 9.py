import os
import random
import string

os.makedirs("img", exist_ok=True)
for _ in range(100):
    name = ''.join(random.choices(string.ascii_uppercase+string.digits, k=5)) + ".png"
    open(os.path.join("img", name), "w").close()