class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email
    def display_user(self):
        print("name", self.name)
        print("email", self.email)
class Student(User):
    def __init__(self, name, email):
        super().__init__(name, email)

    def enroll_course(self, course_name):
        if course_name.strip():
            print("successfully enrolled", course_name.strip())
        else:
            print("pls enter course name")
class Instructor(User):
    def __init__(self, name, email):
        super().__init__(name, email)
    def create_course(self, course_name):
        if course_name.strip():
            print("course created", course_name.strip())
        else:
            print("name should not be empty")
print("student detail")
s_name = input("enter std name ")
s_email = input("enter std email ")
s_course = input("enter course to enroll ")
std = Student(s_name, s_email)
std.display_user()
std.enroll_course(s_course)
print("\n" + "="*30 +")
print("instructor detail")
i_name = input("enter inst name ")
i_email = input("enter inst email ")
i_course = input("enter course name ")
inst = Instructor(i_name, i_email)
inst.display_user()
inst.create_course(i_course)