class Person:
    def __init__(self, name, age, gender):
        self.name, self.age, self.gender = name, age, gender
    def personInfo(self):
        print(f"姓名：{self.name}，年龄：{self.age}，性别：{self.gender}")

class Student(Person):
    def __init__(self, name, age, gender, college, class_name):
        super().__init__(name, age, gender)
        self.college, self.class_name = college, class_name
    def personInfo(self):
        super().personInfo()
        print(f"学院：{self.college}，班级：{self.class_name}")
    def __str__(self):
        return f"Student(Name:{self.name}, College:{self.college}, Class:{self.class_name})"

s = Student("张三", 20, "男", "计算机", "1班")
s.personInfo()
print(s)