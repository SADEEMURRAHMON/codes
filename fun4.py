'''
class Animal:
    def eat(self):
        print("dog is thinning")
class cat(Animal):
    def cat(self):
        print("cat thungura")
c=cat()
c.eat()
c.cat()
'''

'''
class Person:
    def __init__(self, name, age):
        self.name=name
        self.age=age
    def display(self):
        print("Name:",self.name)
        print("Age:",self.age)

class Student(Person):
    def __init__(self,name,age,roll,course):
        Person.__init__(self,name,age)  
        self.roll=roll
        self.course=course
    def display(self):
        Person.display(self)  
        print("Roll:", self.roll)
        print("Course:", self.course)
s1 = Student("sadeem", 20, "410624104093", "data science")
s1.display()
'''

'''
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    def display_vehicle(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
class Car(Vehicle):
    def __init__(self, brand, model, fuel_type, seating_capacity):
        super().__init__(brand, model)  # call parent __init__
        self.fuel_type = fuel_type
        self.seating_capacity = seating_capacity
    def display_car(self):
        self.display_vehicle()  # call parent method
        print("Fuel Type:", self.fuel_type)
        print("Seating Capacity:", self.seating_capacity)
c1 = Car("Toyota", "supra", "petrol", 7)
c1.display_car()
'''

'''
class bank_acc:
    def __init__(self, acc_no, holder_name):
        self.acc_no = acc_no
        self.holder_name = holder_name
    def display_acc(self):
        print("Acc No:", self.acc_no)
        print("Name:", self.holder_name)
class saving_acc(bank_acc):
    def __init__(self, acc_no, holder_name, balance):
        super().__init__(acc_no, holder_name)
        self.balance = balance
    def display_balance(self):
        super().display_acc()
        print("Balance:", self.balance)
class online_acc(saving_acc):
    def __init__(self, acc_no, holder_name, balance):
        super().__init__(acc_no, holder_name, balance)
    def check_balance(self):
        super().display_balance()
        print("Available Balance:", self.balance)
obj = online_acc("SR2006", "sadeem", 8888888)
obj.check_balance()
'''

'''
class secure_bank:
    def __init__(self, username, password, balance):
        self.username=username
        self.password=password
        self.balance=balance
        self.otp=1234       
    def login(self,u,p):
        if u==self.username and p==self.password:
            print("login aiduchu thambi")
            return True
        else:
            print("pass and name thappu da")
            return False
    def verify_otp(self,otp):
        if otp == self.otp:
            print("otp verify aiduchu")
            return True
        else:
            print("otp thappu da")
            return False
    def show_balance(self):
        print("your balanace",self.balance)
    def withdraw(self,amount):
        if amount <= self.balance:
            self.balance = self.balance-amount
            print("withdraw",amount)
            print("balance",self.balance)
        else:
            print("no balance")
u = input("Enter username:")
p = input("Enter password:")
bal = int(input("Enter balance:"))
bank=secure_bank(u,p,bal)
if bank.login(input("Login username:"),input("Login password:")):
    if bank.verify_otp(int(input("Enter OTP:"))):
        bank.show_balance()
        bank.withdraw(int(input("Enter amount to withdraw:")))
'''

'''
class customer:
    def __init__(self,name,mobile):
        self.name=name
        self.mobile=mobile
    def display(self):
        print("name",self.name)
        print("mobile",self.mobile)
class order(customer):
    def __init__(self,name,mobile,prod,qty,price):
        super().__init__(name,mobile)
        self.prod=prod
        self.qty=qty
        self.price=price
    def bill(self):
        total=self.qty*self.price
        print("product",self.prod)
        print("quantity",self.qty,"x",self.price)
        print("total",total)
        return total
class payment(order):
    def pay(self, total):
        if total > 0:
            print(" success paaaaaaaaaa")
        else:
            print("fail aiduchu da paviii")
name=input("enter name ")
mobile= input("enter mobile:")
product=input("enter product:")
qty=int(input("enter qty:"))
price=float(input("enter price: "))
c=payment(name, mobile, product, qty, price)
print("customer details")
c.display()
print("Bill Details")
t=c.bill()
print("Payment Status")
c.pay(t)
'''

'''
class User_Login:
    def login(self,username,password):
        if username=="customer" and password=="food1234":
            print("Login Success")
            return True
        print("Login Failed")
        return False
class Food_Order:
    def place_order(self,food,qty):
        menu = {"pizza":150,"burger":250}
        if food in menu:
            total=menu[food]*qty
            print("Food:",food,"Qty:",qty,"Total:",total)
            return food,qty,total
        print("Food not available")
        return "", 0,0
class Food_Delivery(User_Login,Food_Order):
    def generate_bill(self,food,qty,total):
        print("Bill")
        print("Food:",food)
        print("Quantity:",qty)
        print("Total:",total)
        print("Order Confirmed")
d = Food_Delivery()
if d.login(input("Username:"),input("Password:")):
    f,q,t=d.place_order(input("Food:"),int(input("Qty:")))
    if t>0:
        d.generate_bill(f,q,t)
'''

'''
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
'''

class User:
    def __init__(self,name,email):
        self.name=name
        self.email=email
        
