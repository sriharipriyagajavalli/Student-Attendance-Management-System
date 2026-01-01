# attendance.py

students = {}

def add_student():
    name = input("Enter student name: ")
    students[name] = {"present": 0, "total": 0}
    print("Student added.")

def mark_attendance():
    name = input("Enter student name: ")
    if name in students:
        status = input("Present (P) or Absent (A): ").upper()
        students[name]["total"] += 1
        if status == "P":
            students[name]["present"] += 1
        print("Attendance marked.")
    else:
        print("Student not found.")

def view_attendance():
    for name, data in students.items():
        if data["total"] > 0:
            percentage = (data["present"] / data["total"]) * 100
        else:
            percentage = 0
        print(f"{name}: {percentage:.2f}% attendance")

while True:
    print("\n1. Add Student")
    print("2. Mark Attendance")
    print("3. View Attendance")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        mark_attendance()
    elif choice == "3":
        view_attendance()
    elif choice == "4":
        break
    else:
        print("Invalid choice")