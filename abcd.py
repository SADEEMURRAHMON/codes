'''
n=3
for i in range (1,n+1):
    print(""*(n-i)+"*"*i)
for i in range (n-1,0,-1):
    print(""*(n-i)+"*"*i)
'''



'''
a = input("Enter the elements: ")
print(a)
list= []
for i in a:
    if i not in list:
        if a.count(i) > 1:
            print(i, "=", a.count(i))
        list.append(i)
'''
'''

for i in range (1,101):
    if(i%3==0)and(i%5==0):
        print(i)
'''

'''
a=(input(""))
count=0
for i in a:
    if(i=='a'or i=='e'or i=='i'or i=='o'or i=='u'):
        print(i)
        count=count+1
print(count)
'''

'''
list=[5,2,3,4]
s=list[0]
l=list[0]
for i in list:
    if i<s:
        s=i
    if i>l:
        l=i
print(s)
print(l)
'''
'''
odd=0
even=0
for i in range (1,100):
    if(i%2==0):
        even=even+1
    if(i%2!=0):
        odd=odd+1
print(even)
print(odd)
'''


'''
balance = 1000

while True:
    print("\n1. Balance")
    print("2. Deposit")
    print("3. End")
    op = int(input("Enter the op: "))    
    if op == 1:
        print("Balance:", balance)       
    elif op == 2:
        amount = int(input("Enter the amount: "))
        balance = balance + amount
        print("Deposited successfully!")
        print("New Balance:", balance)        
    elif op == 3:
        print("End of program")
        break       
    else:
        print("Error bro!! Try a valid option.")
'''



'''
cart=[]
total =0
while True:
    print("\n 1. add item")
    print("2. view item")
    print("3. remove cart")
    print("4. total bill")
    print("5. exit")
    choice=int(input("enter your choice  "))
    if choice ==1:
        item = input("enna item")
        price = int(input("price enna"))
        cart.append(item)
        total = total + price
        print(item, "added to cart")
    elif choice == 2:
        print("Cart Items:", cart)
    elif choice == 3:
        item = input("Enter item to remove")
        if item in cart:
            cart.remove(item)
            print(item, "removed")
        else:
            print("Item kedaikala")
    elif choice == 4:
        print("Total Bill=", total)
    elif choice == 5:
        print("tqqqqqq")
        break
    else:
        print("veliya poda")
        '''
        
    


