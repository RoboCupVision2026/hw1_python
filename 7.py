people=list(range(1,234))
idx=0
while len(people)>1:
    idx=(idx+2)%len(people)  #%len(people)是为了防止idx越界
    people.pop(idx)
print("The remaining person is:", people[0])