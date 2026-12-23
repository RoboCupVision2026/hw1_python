a=input()
n=len(a)
huiwen=1
for i in range(n//2):
    if a[i]!=a[n-1-i]:
        huiwen=0
if huiwen==1:
    print("%s is 回文数"%(a))
else:
    print("%s is not 回文数"%(a))