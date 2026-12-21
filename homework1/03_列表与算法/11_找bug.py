"""
第 11 题：找 bug

题面来源：python/1eefd87cf6d4500b8ed2c03c81bbac20_720.png（第六题）
----------------------------------------------------------------------
题目：
    下面这段代码的目的是把 list 中所有的奇数删除，但是这段代码却无法正常运行，
    请你找出来并说明 bug 在哪并且为什么会发生，并进行改正。

        if __name__ == "__main__":
            list = list(range(1000))
            for idx in range(len(list)):
                if list[idx] % 2 == 1:
                    list.pop(idx)

    程序分析：注意 Python 列表的特性：可变（可变对象在遍历中被修改）。

要求：
    - 先在注释里写清楚：为什么 `pop(idx)` 会出错（索引前移 + 遍历范围固定）；
    - 给出至少 2 种正确写法（列表推导式 / 倒序遍历删除 / `while` 循环）；
    - 保留原始 bug 代码作为对照。
"""


def bug():
    a = list(range(1000))
    for idx in range(len(a)):
        if a[idx] % 2 == 1:
            a.pop(idx)
    return a


def fix1():
    return [x for x in range(1000) if x % 2 == 0]


def fix2():
    a = list(range(1000))
    for i in range(len(a) - 1, -1, -1):
        if a[i] % 2 == 1:
            a.pop(i)
    return a


def fix3():
    a = list(range(1000))
    i = 0
    while i < len(a):
        if a[i] % 2 == 1:
            a.pop(i)
        else:
            i += 1
    return a


def solve():
    print("bug：正序遍历时 pop 会让后面的元素前移，下一个元素被跳过；range 长度固定，继续访问会索引越界")
    try:
        bug()
    except IndexError as e:
        print(type(e).__name__, str(e))
    r1 = fix1()
    r2 = fix2()
    r3 = fix3()
    print(len(r1), len(r2), len(r3))
    print(r1 == r2 == r3)


if __name__ == "__main__":
    solve()
