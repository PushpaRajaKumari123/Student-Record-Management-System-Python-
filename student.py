import os

# File to store student records
FILE_NAME = "students.txt"

def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    marks = input("Enter marks: ")

    with open(FILE_NAME, "a") as f:
        f.write(f"{name},{roll},{marks}\n")
    print("✅ Student record added successfully!\n")

def view_students():
    if not os.path.exists(FILE_NAME):
        print("⚠️ No records found!\n")
        return
    
    with open(FILE_NAME, "r") as f:
        data = f.readlines()
        if not data:
            print("⚠️ No records found!\n")
            return
        
        print("\n🎓 Student Records:")
        print("-" * 30)
        for line in data:
            name, roll, marks = line.strip().split(",")
            print(f"Name: {name}, Roll: {roll}, Marks: {marks}")
        print()

def search_student():
    roll = input("Enter roll number to search: ")
    found = False

    if not os.path.exists(FILE_NAME):
        print("⚠️ No records found!\n")
        return
    
    with open(FILE_NAME, "r") as f:
        for line in f:
            name, r, marks = line.strip().split(",")
            if r == roll:
                print(f"🎯 Found: Name: {name}, Roll: {r}, Marks: {marks}\n")
                found = True
                break
    if not found:
        print("❌ Student not found!\n")

def delete_student():
    roll = input("Enter roll number to delete: ")
    if not os.path.exists(FILE_NAME):
        print("⚠️ No records found!\n")
        return

    lines = []
    with open(FILE_NAME, "r") as f:
        lines = f.readlines()
    with open(FILE_NAME, "w") as f:
        deleted = False
        for line in lines:
            if roll not in line:
                f.write(line)
            else:
                deleted = True
    if deleted:
        print("🗑️ Student record deleted!\n")
    else:
        print("❌ Student not found!\n")

def menu():
    while True:
        print("📘 Student Record System")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("👋 Exiting program...")
            break
        else:
            print("❌ Invalid choice! Try again.\n")

# Run the program
menu()
