import os
import random
mulu=os.getcwd()
test=os.path.join(mulu,"test")
os.makedirs(test,exist_ok=True)
i=int(input("输入文件个数"))
j=int(input("输入文件内容行数"))
for n1 in range(i):
    ming=os.path.join(test,str(n1)+".txt")
    with open(ming,'w') as f:
        for n2 in range(j):
            a=chr(random.randint(32,126))
            f.write(a+'\n')

for n1 in range(i):
    ming=os.path.join(test,str(n1)+".txt")
    with open(ming,'r') as f:
        lines=f.readlines()
    content=""
    for line in lines:
        line=line.rstrip('\n')
        line=line+"-python\n"
        content=content+line
    new_ming=os.path.join(test,str(n1)+"-python.txt")
    os.rename(ming,new_ming)
    with open(new_ming,'w') as f:
        f.write(content)