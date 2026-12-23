n = int(input())

temp = n
count = 0
while temp > 0:
    count = count + 1
    temp = temp // 10
print(count)

temp = n
while temp > 0:
    print(temp % 10, end="")
    temp = temp // 10
print()
