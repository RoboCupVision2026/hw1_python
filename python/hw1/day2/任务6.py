lst = list(range(1000))
row=len(lst)
idx=0
while idx<row:
    if lst[idx] % 2 == 1:
        lst.pop(idx)
        idx-=1
        row-=1
    idx+=1
