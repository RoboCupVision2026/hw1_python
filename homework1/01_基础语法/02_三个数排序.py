"""
第 2 题：排序

题面来源：python/aeec1a90d219b99c9e3947c5173b0cd6.png（日期：第 1 天 · 第二题）
----------------------------------------------------------------------
题目：
    输入三个整数 x、y、z，请把这三个数由小到大输出。
    程序分析：
      法一：想办法把最小的数放到 x 上：先比较 x 与 y，如果 x>y 则交换；
            再用 x 与 z 比较，如果 x>z 则交换，这样 x 就是最小；
      法二：将 x、y、z 组成一个列表，然后对列表排序。

要求：
    - 用 `input()` 读入三个整数；
    - 至少实现法一（自己写交换逻辑），再对比 `sorted()` 的结果；
    - 输出格式如：`1 2 3`。
"""

def swap(a , b):
    tmp = a
    a = b
    b = tmp
    return a , b

def solve():
    x = int(input())
    y = int(input())
    z = int(input())
    expected = sorted([x, y, z])
    if x > y:
        x, y = swap(x, y)
    if y > z:
        if x > z:
            y, z = swap(y, z)
            x, y = swap(x, y)
        else:
            y, z = swap(y, z)
    print(x,y,z)
    print([x, y, z] == expected)

if __name__ == "__main__":
    solve()
