class Person:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    def personInfo(self):
        print("姓名:", self.name, "年龄:", self.age, "性别:", self.gender)

class Student(Person):
    def __init__(self, name, age, gender, college, cla):
        super().__init__(name, age, gender)
        self.college = college
        self.cla = cla

    def personInfo(self):
        super().personInfo()
        print("学院:", self.college, "班级:", self.cla)

    def __str__(self):
        return "学生信息: " + self.name + "," +str(self.age) + "岁, " + self.college + self.cla

stu = Student("张三", 18, "男", "经金学院", "2601班")
stu.personInfo()
print(stu)

