import random
import os
import shutil
import string
CHARS = string.ascii_letters + string.digits + string.punctuation
i=int(input("文件个数"))
j=int(input("每个文件行数"))
shutil.rmtree("test",ignore_errors=True)
os.makedirs("test")
for k in range(i):
    with open(f"test/{k}.txt","w") as f:
        for _ in range(j):
            f.write("".join(random.choice(CHARS) for _ in range(10)) +"\n")
for name in os.listdir("test"):
    old=os.path.join("test",name)
    new=old+"-python"
    os.rename(old,new)
    with open(new) as f:
        lines=f.readlines()
    with open(new,"w") as f:
        for line in lines:
            f.write(line.rstrip("\n")+"-python\n")
print("test目录：",os.listdir("test"))