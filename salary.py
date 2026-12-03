from employee_admin import Employee_admin
employee = Employee_admin()
class Salaries:
    def view_salary(self):
        query = 'select * from salary_emp'

        employee.cursor.execute(query)
        row = employee.cursor.fetchall()
        for id,name,email,mobile,date,salary,dept,status in row:
            print(f"{id:<5}{name:<20}{email:<25}{mobile:<15}{date:<15}{salary:<10}{dept:<8}{status}")
    
    def pending_status(self):
        query = 'select * from salary_emp where salary_status = "PENDING"'

        employee.cursor.execute(query)
        row = employee.cursor.fetchall()
        for id,name,email,mobile,date,salary,dept,status in row:
            print(f"{id:<5}{name:<20}{email:<25}{mobile:<15}{date:<20}{salary:<10}{dept:<8}{status}")
    
    def credited_status(self):
        query = 'select *  from salary_emp where salary_status = "CREDITED"'
        
        employee.cursor.execute(query)
        row = employee.cursor.fetchall()
        for id,name,email,mobile,date,salary,dept,status in row:
            print(f"{id:<5}{name:<20}{email:<25}{mobile:<15}{date:<20}{salary:<10}{dept:<8}{status}")
    
    def update_status(self,status,id):
        query = 'update salary set salary_status = %s where emp_id = %s'
        values = (status,id)
        employee.cursor.execute(query,values)
        employee.conn.commit()
        print("updated")
    def update_salary(self,salary,id):
        query = 'update employee set salary = %s where employee_id = %s'
        values = (salary,id)
        employee.cursor.execute(query,values)
        employee.conn.commit()
        print("update sucessfully.")
    def highest_salary(self):
        query = 'select * from salary_emp where salary = (select max(salary) from salary_emp)'
        employee.cursor.execute(query)
        row = employee.cursor.fetchone()
        print(row)
    def lowest_salary(self):
        query = 'select * from salary_emp where salary = (select min(salary) from salary_emp)'
        employee.cursor.execute(query)
        row = employee.cursor.fetchone()
        print(row)

    def total_salary(self):
        query = 'select sum(salary) from salary_emp'
        employee.cursor.execute(query)
        row = employee.cursor.fetchone()
        print("="*25)
        print("="*5,"sai sree laasya",*"*")
        print("="*25)
        print("Total revenue ",''*3,row)
        print("="*25)
    def dept_highest(self):
        query = 'select *  from salary_emp where (dept_name,salary) in (select dept_name,max(salary) over(partition by dept_name) from salary_emp)'

        employee.cursor.execute(query)
        row = employee.cursor.fetchall()
        for i in row:
            print(i)
    def avg(self):
        query = 'select avg(salary) from salary_emp'
        employee.cursor.execute(query)
        row = employee.cursor.fetchall()
        print(row)

    def dept_avg(self):
        query = 'select dept_name,avg(salary) as avg_salary from salary_emp group by dept_name'
        employee.cursor.execute(query)
        row = employee.cursor.fetchall()
        for i in row:
            print(i)
    def dept_sum(self):
        query = 'select dept_name,sum(salary) as sum_dept from salary_emp group by dept_name'
        employee.cursor.execute(query)
        row = employee.cursor.fetchall()
        for i in row:
            print(i)