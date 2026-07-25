'''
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
'''

class BankAccount:
    def __init__(self):
        self.__balance=0
    def deposit(self,amount):
        if amount>0:
            self.__balance+=amount
            print("add money")
        else:
            print("Invalid deposit")
    def withdraw(self,amount):
        if amount<=self.__balance:
            self.__balance-=amount
            print("withdraw money")
        else:
            print("Insufficient Balance")
    def get_balance(self):
        print("Current Balance:",self.__balance)
acc = BankAccount()
while True:
    print("1.Deposit")
    print("2.Withdraw")
    print("3.Check Balance")
    print("4.Exit")
    choice=input("Enter your choice:")
    if choice=="1":
        amt=float(input("Enter amount to deposit: "))
        acc.deposit(amt)
    elif choice=="2":
        amt=float(input("Enter amount to withdraw: "))
        acc.withdraw(amt)
    elif choice="3":
        acc.get_balance()
    elif choice=="4":
        print("Thank you for using Online Banking System")
        break
    else:
        print("Invalid choice!")
