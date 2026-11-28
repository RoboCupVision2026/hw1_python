people=list(range(1,234))
idx=0
row=233
while (row>1):
    idx+=2
    idx%=len(people)
    people.pop(idx)
    row-=1
print(people[0])