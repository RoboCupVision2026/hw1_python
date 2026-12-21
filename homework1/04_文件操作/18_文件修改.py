"""
第 18 题：文件修改

题面来源：python/8a8791d0e531079002b5fa2d617f4bab_720.png（第 7 天 · 第三题）
----------------------------------------------------------------------
题目：
    读取上述 test.txt 的文件内容，分别在文件的开头和结尾处追加字符串 python。
    程序分析：查询 Python 文件对象支持的方法，例如 seek、tell 等等；
    参考 Python 语言及其运用。

要求：
    - 注意 `'a'` 模式只能追加到末尾；
    - 在开头插入需要重写文件（先读全文 → 拼接 → 写回）；
    - 完成后打印修改前后内容对比。
"""


from pathlib import Path


def solve():
    p = Path(__file__).parent / "test.txt"
    old = p.read_text(encoding="utf-8")
    with open(p, "a", encoding="utf-8") as f:
        f.write("python")
    new = "python" + old + "python"
    p.write_text(new, encoding="utf-8")
    print("修改前:")
    print(old)
    print("修改后:")
    print(new)


if __name__ == "__main__":
    solve()
