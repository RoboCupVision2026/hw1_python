#任务一
import os
import statistics
from tempfile import tempdir


def ok(u,v,w):
    if(u==v or u==w or v==w):
        return 0
    else:
        return 1
ans=0
for i in range(1,4):
    for j in range(1,4):
        for k in range(1,4):
            if(ok(i,j,k)):
                ans+=1
print(ans)

#第二题

a=int(input())
b=int(input())
c=int(input())
if(a>b):
    temp=a
    a=b
    b=temp
if(c<b):
    temp=c
    c=b
    b=temp
if(a>b):
    temp=a
    a=b
    b=temp
print(a,b,c)

#第三题

num=[0]*25
num[1]=1
num[2]=1
for i in range(3,20):
    num[i]=num[i-1]+num[i-2]
    print(num[i])

#数字位数

cur=int(input())
res=cur
bit=0
while(res>0):
    print(res%10)
    res=res//10
    bit+=1
print(bit)

#回文数

cur=int(input())
res=cur
bit=0
flag=1
while(res>0):
    bit+=1
    res=res//10
for i in range(1,bit):
    opp=bit-i+1
    a=cur//(pow(10,i-1))
    a=a%10
    b=cur//pow(10,opp-1)
    b=b%10
    if(a!=b):
        flag=0
if(flag):
    print("yes")
else:
    print("no")

#