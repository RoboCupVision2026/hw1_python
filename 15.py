import os
import random
import string

os.makedirs("test", exist_ok=True)
num_files=int(input("Enter the number of files to create: "))
num_lines=int(input("Enter the number of lines per file: "))
for i in range(num_files):
    fname=f"file{i}.txt"
    with open(os.path.join("test", fname), "w") as f:
        for _ in range(num_lines):
            f.write(''.join(random.choices(string.ascii_letters, k=10)) + "\n")

for fname in os.listdir("test"):
    os.rename(os.path.join("test", fname), os.path.join("test", fname +"-python"))