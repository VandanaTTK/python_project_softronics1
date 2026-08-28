employees=[]
def add_employee():
    id=input("Enter employee id:")
    name=input("Enter employee name:")
    dep=input("Enter the departement:")
    employee={"id":id,"name":name,"dep":dep}
    employees.append(employee)
def view_employee():
    for employee in employees:
        print("id",employee["id"])
        print("name",employee["name"])
        print("depatment",employee["dep"])
def search_employee():
    id=input("Employee id :")
    for employee in employees:
        if employee["id"]==id:
            print("Name:",employee["name"])
            print("Id:",employee["id"])
            print("Department:",employee["dep"])
def update_employee():
    id=input("Enter employee id:")
    for employee in employees:
        if employee["id"]==id:
            employee["name"]=input("Enter the name to update")
            employee["dep"]=input("Enter department to update")
            print("Employee name:",employee["name"])
            print("Employee department:",employee["dep"])
        else:
            print("id not found")
def delete_employee():
    id=input("Enter employeeid:")
    for employee in employees:
        if employee["id"]==id:
            employees.remove(employee)
def total_employee():
    length=len(employees)
    print("Total employees:",length)
while True:
    print("1.ADD EMPLOYEE")
    print("2.VIEW EMPLOYEE")
    print("3.SEARCH EMPLOYEE")
    print("4.UPDATE EMPLOYEE")
    print("5.DELETE EMPLOYEE")
    print("6.TOTAL EMPLOYEE")
    print("7.EXIT")
    ch=input("Enter your choice:")
    if ch=="1":
        add_employee()
    elif ch=="2":
        view_employee()
    elif ch=="3":
        search_employee()
    elif ch=="4":
        update_employee()
    elif ch=="5":
        delete_employee()
    elif ch=="6":
        total_employee()
    elif ch=="7":
        print("Program ends")
        break
    else:
        print("invalid")


