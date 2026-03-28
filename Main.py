student = {}

def savedata():
    with open("data.txt", "w") as f:
        for id in student:
            f.write(f"{id}: {student[id]}\n")


def addstudent():
    id = int(input("Enter the id: "))
    Name = input("Enter the name: ")
    Age = int(input("Enter the age: "))
    Address = input("Enter the student address: ")

    if id in student:
        print("Data is already present")
    else:
        student[id] = {
            "Name": Name,
            "Age": Age,
            "Address": Address
        }
        savedata()
        print("Student added successfully")


def removestudent():
    ID = int(input("Enter the id to remove: "))
    
    if ID in student:
        del student[ID]
        savedata()
        print("Student removed")
    else:
        print("Data is not present")


def search():
    ID = int(input("Enter the id to search: "))
    
    if ID in student:
        print(f"Name: {student[ID]['Name']}")
        print(f"ID: {ID}")
        print(f"Age: {student[ID]['Age']}")
        print(f"Address: {student[ID]['Address']}")
    else:
        print("Data is not present")


def viewStudent():
    try:
        with open("data.txt", "r") as f:
            data = f.read()
            if data == "":
                print("Database is empty")
            else:
                print(data)
    except FileNotFoundError:
        print("File not found")


while True:
    operation = int(input("\nWelcome To Student Management:\n1.ADD\n2.REMOVE\n3.SEARCH\n4.View data\n5.EXIT\n: "))

    match operation:
        case 1:
            addstudent()
        case 2:
            removestudent()
        case 3:
            search()
        case 4:
            viewStudent()
        case 5:
            print("Exiting...")
            break
        case _:
            print("Enter 1, 2, 3, 4 or 5")