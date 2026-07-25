file=open("file.txt","r")
a = file.read()
print(a)
file.close()

file2 = open('test.txt', 'w')
file2.write(a)
file2.close()

file2 = open('test.txt', 'a')
file2.write(a)
file2.close()

file=open("file.txt","r")
a = file.readlines()
print(a)
file.close()