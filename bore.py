'''
std=[]
for i in range(5):
    print("enter student")
    name=input("enter ur name:")
    age=input("enter ur age:")
    mark=input("enter ur mark:")
    student=[name,age,mark]
    std.append(student)
print("data base")
for s in std:
    print("name:",s[0],"age:",s[1],"marK:",s[2])
'''



'''
even=[]
odd=[]
prime=[]
comp=[]
for i in range(100,201):
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)
    for j in range (2,i):
        if i %j==0:
            comp.append(i)
            break
        else:
            prime.append(i)
print(f"even num:{even}\n no of even:{len(even)}")
print(f"odd num:{odd}\n no of odd:{len(odd)}")
print(f"prime num:{prime}\n no of prime:{len(prime)}")
print(f"comp num:{comp}\n no of comp:{len(comp)}")
'''


'''
std=[]
bench=[]
ns=int(input("no of student:"))
b=int(input("no of bench:"))
for i in range(ns):
    name=input("enter student name:")
    std.append(name)
    bn=input("enter bench num:")
    bench.append(bn)
    
check=input("enter name:")
if check in std:
    if bn in bench:
        print("present")
    else:
        print("absent")
else:
    print("poda dai ")
    
'''

















    
