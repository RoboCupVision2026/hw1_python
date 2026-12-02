f=[0]*21
f[0]=0
f[1]=1
for i in range(2,20):
    f[i]=f[i-1]+f[i-2]
for i in range(0,20):
    print(f[i])
