"""类的继承与魔术方法（原题第3题）。

1. 创建 Person 类，包含姓名、年龄、性别，personInfo 方法打印个人信息。
2. 创建 Student 类继承 Person，增加学院和班级属性，重写 personInfo。
3. 为 Student 重写 __str__，返回学生信息。
"""


class Person:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    def personInfo(self):
        print(f"姓名：{self.name}，年龄：{self.age}，性别：{self.gender}")


class Student(Person):
    def __init__(self, name, age, gender, college, class_name):
        super().__init__(name, age, gender)
        self.college = college
        # class 是 Python 关键字，所以用 class_name 保存班级信息。
        self.class_name = class_name

    def personInfo(self):
        super().personInfo()
        print(f"学院：{self.college}，班级：{self.class_name}")

    def __str__(self):
        return (
            f"姓名：{self.name}，年龄：{self.age}，性别：{self.gender}，"
            f"学院：{self.college}，班级：{self.class_name}"
        )


if __name__ == "__main__":
    student = Student(
        "张三", 20, "男", "人工智能学院", "计算机科学与技术2301班"
    )
    # 重写后的 personInfo 会先调用父类方法，再打印学院和班级。
    student.personInfo()
    # print(student) 会自动调用重写后的 __str__。
    print(student)
