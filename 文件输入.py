import random
import os
with open("D:\\随机数文件",'w') as f:
    for i in range(10):
        a=random.randint(1,100)
        b=random.randint(1,100)
        c=random.randint(1,100)
        f.write('%d,%d,%d'%(a,b,c)+'\n')
lie=[]
with open("D:\\随机数文件",'r') as f:
    for line in f:
        line=line.strip()
        d=line.split(",")
        lie.append(int(d[1]))
lie.sort()
middle=(lie[4]+lie[5])/2
average=sum(lie)/len(lie)
print("max=",max(lie))
print("min=",min(lie))
print("average=",average)
print("middle=",middle)


