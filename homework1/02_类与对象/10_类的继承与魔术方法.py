"""
第 10 题：类的继承与魔术方法

题面来源：python/9bc30ef89cf6ff2c4bfb1a4c73e74aea.png（第三题（该天第一、二题截图被截断））
----------------------------------------------------------------------
题目：
    1. 创建 Person 类，属性有姓名、年龄、性别；创建方法 personInfo，打印这个人的信息；
    2. 创建 Student 类，继承 Person 类，属性有学院 college、班级 class；
       重写父类 personInfo 方法，除了打印父类信息外，将学生的学院、班级信息也打印出来；
    3. 重写 __str__ 方法，返回 student 的信息。
    程序分析：善用搜索引擎；查询 Python 魔术方法。

要求：
    - `Person.__init__(self, name, age, gender)`；
    - `Student.__init__` 里调用 `super().__init__(...)`；
    - 重写 `personInfo()` 与 `__str__()`，`print(student)` 时输出学生信息。
"""


class Person:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    def personInfo(self):
        print(f"姓名：{self.name}，年龄：{self.age}，性别：{self.gender}")


class Student(Person):
    def __init__(self, name, age, gender, college, cls):
        super().__init__(name, age, gender)
        self.college = college
        self.cls = cls

    def personInfo(self):
        super().personInfo()
        print(f"学院：{self.college}，班级：{self.cls}")

    def __str__(self):
        return f"姓名：{self.name}，年龄：{self.age}，性别：{self.gender}，学院：{self.college}，班级：{self.cls}"


def solve():
    s = Student("张三", 20, "男", "计算机学院", "1班")
    s.personInfo()
    print(s)


if __name__ == "__main__":
    solve()
