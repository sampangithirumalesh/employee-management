from employee_admin import Employee_admin
from add_employee import Add
from salary import Salaries
from attendence import Attendence
from user_login import Login

print("="*30)
print("*"*5,'LAASYA SOLUTIONS','*'*5)
print("="*30)

employee = Employee_admin()
add = Add()
salary = Salaries()
attendence = Attendence()
login = Login()
max_limit = 0

print("\n1. | Login |")
print("2. | Signup |")
choose = input("Enter 1. Login (or) 2. Signup :")
if choose == '1':
    while max_limit < 5:
        username = input("Enter the username : ")
        password = input("Enter the password : ")
        
        if login.user_login(username,password):
            while True:
                print("*"*5,"LAASYA SOLUTIONS","*"*5 )
                print("1.Employees")
                print("2.Modification")
                print("3.New Employee")
                print("4.check salary")
                print("5.salary")
                print("6.view report")
                print("7.attendence")
                print("8.close()")

                choose = input("Enter the options : ")

                if choose == '1':
                    while True:
                        print("1.View all Employees")
                        print("2.Check Employee")
                        print("3.Back ->")
                        choose = input("Enter the Selection : ")
                        if choose == '1':
                            employee.view_employees()
                        elif choose == '2':
                            id = input("Enter the ID : ")
                            employee.view_employee(id)
                        elif choose == '3':
                            break
                elif choose == '2':
                    while True:
                        print("1.Name")
                        print("2.Email")
                        print("3.Mobile number")
                        print("4.Back ->")
                        choose = input("Enter the Selection : ")
                        if choose == '1':
                            id = input("Enter the ID : ")
                            modify = input("Enter the name : ")
                            employee.name_modify(modify,id)
                        elif choose == '2':
                            id = input("Enter the ID : ")
                            email = input("Enter email : ")
                            if email.endswith("@gmail.com" or "@Email.com"):
                                employee.email_modify(email,id)
                            else:
                                print("invalid email")
                        elif choose == '3':
                            id = input("Enter the ID : ")
                            mobile = input("Enter the Mobile number : ")
                            if len(mobile) == 10 and mobile.isdigit() and mobile.startswith(("6","7","8","9")):
                                employee.mobile_modify(mobile,id)

                        elif choose == '4':
                            break
                elif choose == '3':
                    while True:
                        print("\n1.Add employee")
                        print("2.Remove")
                        print("3.ADD attendence")

                        print("4.Back -> ")
                        choose = input("Enter the options : ")
                        if choose == '1':
                            id = input("Enter new ID : ")
                            name = input("Enter the name : ")
                            email = input("Enter the email : ")
                            if email.endswith("@gmail.com" or "@email.com"):
                                mobile = input("Enter the mobile number : ")
                                if len(mobile) == 10 and mobile.isdigit() and mobile.startswith(("6","7","8","9")):
                                    date = input("Enter the joining date : ")
                                    designation = input("Enter the designation (or) Role: ")
                                    salary = input("Enter the salary based on AGREEMENT : ")
                                    dept = input("Enter the Department sector : ")
                                    add.add_new_employee(id,name,email,mobile,date,designation,salary,dept)
                                else:
                                    print("invalid mobile number : ")
                            else:
                                print("invalid email")
                        elif choose == '2':
                            id = input("Enter the ID : ")
                            add.delete_employee(id)
                        elif choose == '3':
                            while True:
                                print("1. add attendence ")
                                print("2. Salary")
                                print("3. Back ->")
                                choose = input("Enter the options : ")
                                if choose == '1':
                                    id = input("Enter the ID : ")
                                    attend = input("Enter the attend : ")
                                    absent = input("Enter the absent : ")
                                    attendence.add_new_attend(attend,absent,id)
                                elif choose == '2':
                                    id = input("Enter the ID : ")
                                    attendence.salary_attend(id)
                                elif choose == '3':
                                    break
                        elif choose == '4':
                            break
                elif choose == '4':
                    while True:
                        print("\n1.view all salaries")
                        print("2.check salary status")
                        print("3.Back ->")

                        choose = input("Enter the options : ")
                        if choose == '1':
                            salary.view_salary()
                        elif choose == '2':
                            while True:
                                print("\n1.credited")
                                print("2.pending")
                                print("3.Back ->")
                                choose = input("Enter the option : ")
                                if choose == '1':
                                    salary.credited_status()
                                elif choose == '2':
                                    salary.pending_status()
                                elif choose == '3':
                                    break
                        elif choose == '3':
                            break
                            
                        

                elif choose == '5':
                    while True:
                        print("\n1.credit salary")
                        print("2.update status ")
                        print("3.Back ->")
                        choose = input("Enter the options : ")
                        if choose == '1':
                            id = input("Enter the ID : ")
                            salarys = input("Enter the salary : ")
                            salary.update_salary(salarys,id)
                        elif choose == '2':
                            id = input("Enter the ID : ")
                            status = input("Enter the status : ").upper()
                            if status in('PENDING' or CREDITED):
                                salary.update_status(status,id)
                            else:
                                print("invalid")

                        elif choose == '3':
                            break
                elif choose == '6':
                    while True:
                        print("\nview report")
                        print("1.highest salary")
                        print("2.lowest salary")
                        print("3.report salary")
                        print("4.Back ->")
                        choose = input("Enter the selection : ")
                        if choose == '1':
                            salary.highest_salary()
                        elif choose == '2':
                            salary.lowest_salary()
                        elif choose == '3':
                            while True:
                                print("1.total salary")
                                print("2.highest each department")
                                print("3.average")
                                print("4.back ->")
                                choose = input("Enter the selection : ")
                                if choose == '1':
                                    while True:
                                        print("1.view")
                                        print("2.dept")
                                        print("3. Back ->")
                                        choose = input("Enter the selection : ")
                                        if choose == '1':
                                            salary.total_salary()
                                        elif choose == '2':
                                            salary.dept_sum()
                                        elif choose == '3':
                                            break

                                elif choose == '2':
                                    salary.dept_highest()
                                elif choose == '3':
                                    while True:
                                        print("1.all employee")
                                        print("2.dept average")
                                        print("3.Back ->")
                                        choose = input("Enter the selection : ")
                                        if choose == '1':
                                            salary.avg()
                                        elif choose == '2':
                                            salary.dept_avg()
                                        elif choose == '3':
                                            break
                                elif choose == '4':
                                    break
                        elif choose == '4':
                            break
                elif choose == '7':
                    while True:
                        print("1.attendence")
                        print("2.daily attendence")
                        print("3.Back ->")
                        choose = input("Enter the options : ")
                        if choose == '1':
                            attendence.view_attend()
                        elif choose == '2':
                            while True:
                                print("1.attendence")
                                print("2.absent")
                                print("3.Back ->")
                                choose = input("Enter the options : ")
                                if choose == '1':
                                    id = input("Enter the ID : ")
                                    attendence.attend_employee(id)
                                elif choose == '2':
                                    id = input("Enter the ID : ")
                                    attendence.absent_employee(id)
                                elif choose == '3':
                                    break
                        elif choose == "3":
                            break
                elif choose == '8':
                    employee.cursor.close()
                    employee.conn.close()
                    break
            break
        else:
            print("invalid password and username")
            max_limit += 1
            
            
elif choose == '2':
    print("| Signup |")
    username = input("Enter the name : ")
    full_name = input("Enter the Full Name : ")
    email = input("Enter the Email : ")
    if email.endswith("@gmail.com" or "@email.com"):
        mobile = input("Enter the Mobile Number : ")
        if len(mobile) == 10 and mobile.isdigit() and mobile.startswith(("6","7","8","9")):
            password = input("Enter the password : ")
            if len(password) >= 8 and any(ch.isupper() for ch in password) and any(ch.isdigit() for ch in password):
                login.new_user(username,password,full_name,email,mobile)
            else:
                print("password Not Fitted")


        else:
            print("invalid Mobile Number ..")
    else:
        print("invalid Email ID")
    