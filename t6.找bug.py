# 姓名：朱大为
# 正向删除后元素会左移，继续按原长度遍历会跳过元素，最后还会越界。
number = list(range(1000))
for idx in range(len(number) - 1, -1, -1):
    if number[idx] % 2 == 1:
        number.pop(idx)
print(number)
