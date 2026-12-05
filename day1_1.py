count=0
for i in range(1,5):
    for j in range(1,5):
        for k in range(1,5):
            if i!=j and j!=k and i!=k:
                count+=1
                print(i*100+j*10+k,end=" ")
print(f"一共可以组成{count}个无重复数字的三位数")