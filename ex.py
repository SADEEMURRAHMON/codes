''''name=input("enter ur name:")
add=input("enter ur address:")
phn=input("enter ur phone num:")
a=int(input("enter the unit:"))
if(a<100):
    print("electrict bill is free")
    gt=0
elif(100<a<500):
    gt=a*5
elif(500<a<1000):
    gt=a*10
else:
    gt=a*20
print("electrict bill")
print("enter ur name:",name)
print("enter ur address:",add)
print("enter the unit:",phn)

print("grand total:",gt)'''

'''age=int(input("enter ur age:"))
if not(age<18):
    print("u r not eligible")
else:
    print("u r eligible")'''

'''from array import array
L1=array[10,20,30]
L2=array[10,20,30]
L3=L1
print(L1==L2)
print(L2==L3)
print(L1 is L3)
print(L2 is L3)'''

'''list=[1,2,3] #for loop
print("the list:",list)
for i in range(2,-1,-1):
     print((list)[i])'''

'''list=[1,2,3]
b=[]
print("the list:",list)
count=2
while(count>=0):
    print(list[count])
    count=count-1
    b.append(list[count])
    print(b)'''

age=19
if(age>18):
    print("adult")
    pass
else:
    print("teen")
print("no age found")

