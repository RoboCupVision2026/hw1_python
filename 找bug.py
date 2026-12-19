a=list(range(1000))
n=len(a)
idx=0
while idx<n:
    if a[idx]%2==1:
        a.pop(idx)
        n=n-1
    else:
        idx=idx+1