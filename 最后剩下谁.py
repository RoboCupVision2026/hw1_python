n=list(range(1,8))
i=0
while len(n)>1:
    j=(i+2)%len(n)
    n.pop(j)
    i=j%len(n)
print(n[0])