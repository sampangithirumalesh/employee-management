from employee_admin import Employee_admin
employee = Employee_admin()
class Login:
    def user_login(self,username,password):
        query = 'select username,password_,user_name from user_login where username =%s and password_ = %s'

        values = (username,password)
        employee.cursor.execute(query,values)
        
        row = employee.cursor.fetchone()
        if row:
            user,paswrd,name = row
            if username == user:
                if password == paswrd:
                    print(f"\nHi {name} --Welcome-- \n login sucessfull")
                    return True
                else:
                    print("invalid password !")
                    return False
            else:
                print("invalid username ")
                return False
        
    def new_user(self,username,password,full_name,email,mobile):
        query = '''
        insert into user_login values(
        %s,%s,%s,%s,%s
        )
        '''
        values = (username,password,full_name,email,mobile)
        employee.cursor.execute(query,values)
        employee.conn.commit()
        print("create a account ...\n now login")

