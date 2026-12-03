import mysql.connector as sql
class Employee_admin:
    def __init__(self):
        self.conn = sql.connect(
            host = 'localhost',
            user = 'root',
            password = 'Laasya@123',
            database = 'company'
        )
        self.cursor = self.conn.cursor()
    def view_employees(self):
        query = 'select * from employees'

        self.cursor.execute(query)

        row = self.cursor.fetchall()
        for id,name,email,mobile,date1,salary,dept in row:
            date = str(date1)
            print(f"{id:<5}{name:<25}{email:<25}{mobile:<15}{date:<15}{salary:<10}{dept:<10}")
    
    def view_employee(self,id):
        query = 'select * from employees where employee_id = %s'

        self.cursor.execute(query,(id,))

        row = self.cursor.fetchone()
        if row:
            id,name,email,mobile,date1,salary,dept = row
            date = str(date1)
            print(f"{id:<5}{name:<25}{email:<25}{mobile:<15}{date:<15}{salary:<10}{dept:<10}")

    def name_modify(self,modify,id):
        query = "update employee set emp_name = %s where employee_id = %s"
        values = (modify,id)
        self.cursor.execute(query,values)

        self.conn.commit()
        print("update sucessfully")
    def email_modify(self,email,id):
        query = "update employee set emp_email = %s where employee_id = %s"
        values = (email,id)
        self.cursor.execute(query,values)

        self.conn.commit()
        print("upadte sucessfully")
    def mobile_modify(self,mobile,id):
        query = "update employee set emp_phone = %s where employee_id = %s"
        values = (mobile,id)
        self.cursor.execute(query,values)
        self.conn.commit()
        print("update sucessfully")

    





