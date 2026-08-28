students=[]
def add_students():
    id=input("Enter studendid:")
    name=input("Enter studentname:")
    course=input("Enter the course:")
    student={"id":id,"name":name,"course":course}
    students.append(student)
    print("Student added successfully")
def view_students():
    for student in students:
        print("id:",student["id"])
        print("Name:",student["name"])
        print("Course:"),student["course"]
def search_student():
    id=input("Enter Studentid:")
    for student in students:
        if student["id"]==id:
            print("id:",student["id"])
            print("Name:",student["name"])
            print("Course:",student["course"])
        else:
            print("Student not found")
def update_student():
    id=input("Enter Student id:")
    for student in students:
        if student["id"]==id:
            student["name"]=input("Enter new student name:")
            print("Updated")
def remove_student():
    id=input("Enter Student id:")
    for student in students:
        if student["id"]==id:
            students.remove(student)
            print("Student removed")
        else:
            print("Student not found")
def total_student():
    print("Total students:",len(students))
while True:
    print("1.ADD STUDENT")
    print("2.VIEW STUDENTS")
    print("3.SEARCH STUDENT")
    print("4.UPDATE STUDENT")
    print("5.REMOVE STUDENT")
    print("6.TOTAL STUDENTS")
    print("7.EXIT")
    choice=input("Enter your choice:")
    if choice=="1":
        add_students()
    elif choice=="2":
        view_students()
    elif choice=="3":
        search_student()
    elif choice=="4":
        update_student()
    elif choice=="5":
        remove_student()
    elif choice=="6":
        total_student()
    elif choice=="7":
        print("program completed")
        break
    else:
        print("invalid")