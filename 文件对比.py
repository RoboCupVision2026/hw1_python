import os
mulu=os.getcwd()
first=os.path.join(mulu,"test.txt")
second=os.path.join(mulu,"copy_test.txt")
with open(first,'r') as f1:
    line1=f1.readlines()
with open(second,'r') as f2:
    line2=f2.readlines()
n1=len(line1)
n2=len(line2)
n=max(n1,n2)
diff=0
for i in range(n):
    if i<n1 and i<n2:
        if line1[i]!=line2[i]:
            print(i+1)
            diff=diff+1
    elif i>=n2:
        print(i+1)
        diff=diff+1
if diff==0:
    print("文件相同")