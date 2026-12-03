from employee_admin import Employee_admin
employee = Employee_admin()
class Attendence:
    def view_attend(self):
        query = 'select * from attend'
        employee.cursor.execute(query)
        row = employee.cursor.fetchall()
        for i in row:
            print(i)
        
    def attend_employee(self,id):
        query = 'update attend set attend = attend + 1 where employee_id = %s'
        values = (id,)
        employee.cursor.execute(query,values)
        employee.conn.commit()
        print("absent")
    
    def absent_employee(self,id):
        query = 'update attend set absent = absent + 1 where employee_id = %s'
        values = (id,)
        employee.cursor.execute(query,values)
        employee.conn.commit()
        print("absent")

    def add_new_attend(self,id,attend,absent):
        query = 'insert into attendence values(%s,%s,%s)'
        values = (id,attend,absent)
        employee.cursor.execute(query,values)

        employee.conn.commit()
        print("added successfully")
        
    def salary_attend(self,id):
        query = 'insert into salary(emp_id) values (%s)'
        values = (id,)
        employee.cursor.execute(query,values)
        employee.conn.commit()
        print("added succesfully.")
