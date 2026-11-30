# 1. 父类 Person
class Person:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    def personInfo(self):
        print(f"姓名：{self.name}，年龄：{self.age}，性别：{self.gender}")


# 2. Student 继承 Person
class Student(Person):
    def __init__(self, name, age, gender, college, cls):
        super().__init__(name, age, gender)
        self.college = college
        self.cls = cls  

    def personInfo(self):
        # 调用父类方法打印个人基础信息
        super().personInfo()
        # 额外打印学院、班级
        print(f"学院：{self.college}，班级：{self.cls}")

    # 3. 重写 __str__ 魔术方法
    def __str__(self):
        return f"姓名：{self.name}，年龄：{self.age}，性别：{self.gender}，学院：{self.college}，班级：{self.cls}"


# 测试代码
if __name__ == '__main__':
    s = Student("奶龙", 19, "男", "计算机学院", "唐笑2班")
    s.personInfo()
    print("-" * 30)
    print(s)  # 会自动调用 __str__
