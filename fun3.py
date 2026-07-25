'''
class book:
    def display(self):
        print("author name: sadeem ")
b=book()
b.display()
'''

'''
class dog:
    def display(self):
        print("dog is barking ")
b1=dog()
b1.display()
'''

'''
class Student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def show(self):
        print("name",self.name)
        print("age",self.age)
s1=Student("sadeem",20)
s1.show()
'''

'''
class car:
    def __init__(self, brandname,colour):
        self.brandname=brandname
        self.colour=colour
    def show(self):
        print("brandname",self. brandname)
        print("colour",self.colour)

1=car("bmw","gold")
c1.show()
'''

'''
class bank:
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance
    def show(self):
        print("name",self.name,"balance",self.balance)
s1=bank("sadeem",20000)
s1.show()
'''

'''
class Student:
    def __init__(self, name, rollno, mark):
        self.name=name
        self.rollno=rollno
        self.mark=mark
    def display(self):
        print("name:",self.name)
        print("rollno:",self.rollno)
        print("mark:",self.mark)
    def result(self):
        if self.mark >= 50:
            print("pass")
        else:
            print("fail")
s1 = Student("sadeem", 93, 100)
s2 = Student("sridharan", 111, 35)
s1.display()
s1.result()
s2.display()
s2.result()
'''

'''
class employee:
    def __init__(self,empid,name,salary):
        self.empid=empid
        self.name=name
        self.salary=salary
    def display(self):
        print("empid:",self.empid)
        print("nams:",self.name)
        print("Salary:",self.salary)
    def bonus(self):
        if self.salary >= 50000:
            print("bonus:",self.salary*10/100)
        else:
            print("bonus:",self.salary*5/100)
s1 = employee(100, "Sadeem",100000)
s2 = employee(102, "ali", 45000)
s3 = employee(103, "sridhar", 50)
s1.display()
s1.bonus()
s2.display()
s2.bonus()
s3.display()
s3.bonus()
'''

'''        
class Laptop:
    def __init__(self,brand,ram):
        self.brand=brand
        self.ram=ram
    def display(self):
        print(self.brand,self.ram)
l1 = Laptop("HP", "8GB")
l2 = Laptop("asus", "64GB")
l1.display()
l2.display()
'''

'''
class movie:
    def __init__(self, name, director, rating):
        self.name = name
        self.director=director
        self.rating=rating
    def display(self):
        print(self.name, self.director, self.rating)
m1 = movie("chikkam","sadeem",9)
m2 = movie("poruki","sridhar",2)
m1.display()
m2.display()
'''

'''
class Movie:
    def __init__(self, name, director, rating):
        self.name=name
        self.director=director
        self.rating=rating
    def display(self):
        print( self.name, self.director, self.rating)
name=input("Enter the movie name:")
director=input("Enter the director name:")
rating=float(input("Enter the ratings:"))
m1=Movie(name, director, rating)
name=input("Enter the movie name:")
director=input("Enter the director name:")
rating=float(input("Enter the ratings:"))
m2=Movie(name, director, rating)
m1.display()
m2.display()
'''

'''
class employee:
    def __init__(self,empid,name,salary,dep):
        self.empid=empid
        self.name=name
        self.salary=salary
        self.dep=dep
    def display(self):
        print(self.empid,self.name,self.salary,self.dep)
n=int(input("enter no of emp"))
empty=[]
for n in range(n):
    empid=input("enter id ")
    name=input("enter name ")
    salary=input("enter salary ")
    dep=input("enter dep")
    a=employee(empid, name, salary, dep)
    empty.append(a)
print("empty detail")
for n in empty:
    n.display()
'''
