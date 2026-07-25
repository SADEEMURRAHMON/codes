FILE_NAME = "students.txt"
file = open(FILE_NAME, "a")
file.close()
while True:
    print("\nSTUDENT SYSTEM")
    print("1. Add 2. View 3. Exit")
    choice = input("Enter choice: ").strip()
    if choice == "1":
        roll = input("roll no:")
        name = input("name:")
        dept = input("department:")
        mark = input("mark:")
        file = open(FILE_NAME, "a")
        file.write(f"{roll},{name},{dept},{mark}\n")
        file.close()
        print("Added successfully!")
    elif choice == "2":
        file = open(FILE_NAME, "r")
        print("\nRoll No Name Dept Mark")
        print("-" * 35)
        for line in file:
            data = line.strip().split(",")
            print(f"{data[0]} | {data[1]} | {data[2]} | {data[3]}")
        file.close()
    elif choice == "3":
        print("seri kelambu!")
        break  
    else:
        print("thappu pa")