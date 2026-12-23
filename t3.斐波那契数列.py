# 姓名：朱大为
a = 0
b = 1
c = 1
print(a, b, c, end=" ")
for x in range(3, 20):
    a = b
    b = c
    c = a + b
    print(c, end=' ')
print()
