class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display_person(self):
        print("person info")
        print("name:",self.name)
        print("age:",self.age)
class Doctor(Person):
    def __init__(self,name,age,dept):
        Person.__init__(self,name,age)
        self.dept=dept
    def display_doctor(self):
        print("\ndoctor info")
        print("department:",self.dept)
class Patient(Person):
    def __init__(self,name,age,disease):
        Person.__init__(self,name,age)
        self.disease=disease
    def display_patient(self):
        print("\npatient info")
        print("disease:",self.disease)
class Medical_Intern(Doctor,Patient):
    def __init__(self,name,age,dept,disease,id):
        Doctor.__init__(self,name,age,dept)
        Patient.__init__(self,name,age,disease)
        self.id=id
    def display_intern(self):
        print("\nintern info")
        print("intern id:",self.id)
name = input("Enter name:")
age = int(input("Enter age:"))
dept = input("Enter department:")
disease = input("Enter disease:")
id = input("Enter intern id:")
hms = Medical_Intern(name,age,dept,disease,id)
hms.display_person()
hms.display_doctor()
hms.display_intern()


