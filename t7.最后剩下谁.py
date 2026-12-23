# 姓名：朱大为
people = list(range(1, 234))
idx = 0
while len(people) > 1:
    idx = (idx + 2) % len(people)
    del people[idx]
print(people[0])
