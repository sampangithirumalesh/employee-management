from employee_admin import Employee_admin

add = Employee_admin()

class Add:
    def add_new_employee(self,id,name,email,mobile,date,designation,salary,dept):
        query = '''
        insert into employee values(
        %s,%s,%s,%s,%s,%s,%s,%s
        )
        '''
        values = (id,name,email,mobile,date,designation,salary,dept)
        add.cursor.execute(query,values)
        add.conn.commit()
        print("Added new employee")
    
    def delete_employee(self,id):
        query = 'delete from employee where employee_id = %s'
        value = (id,)
        add.cursor.execute(query,value)
        add.conn.commit()
        print("Delete sucessfully..")
