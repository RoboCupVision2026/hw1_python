class person:
    def __init__ (self,name,age,gender):
        self.name=name
        self.age=age
        self.gender=gender
    def personinfo(self):
        print(self.name,self.age,self.gender)
class student(person):
    def __init__(self,name,age,gender,college,class_):
        person.__init__(self,name,age,gender)
        self.college=college
        self.class_=class_
    def personinfo(self):
        print(self)
    def __str__(self):
        return"%s %d %s %s %s"%(self.name,self.age,self.gender,self.college,self.class_)

s1=student('sql',18,'male','xjtu','class-1')
s1.personinfo()