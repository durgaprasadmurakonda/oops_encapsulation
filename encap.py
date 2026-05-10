class Product:
    def __init__(self):
        self.price = 0
    def set_price(self,price):
        if price >0:
            self.__price = price
            print("price update successfully:--- ")
        else:
            print("price must be greater than 0 ")
    def apply_discount(self,percent):
        if percent >50:
            print("discount cannot exceed 50")
        elif percent <0:
            print("invalid discount")
        else:
            discount_amount = (self.__price * percent)/100
            self.__price -= discount_amount
            print(f"{percent}% discount applyed")
    def get_price(self):
        return self.__price
        
P = Product()

price = float(input("enter price here:---"))
P.set_price(price)


discount = float(input("enter discount here:---"))
P.apply_discount(discount)

print("final price",P.get_price())



class Mobile:
    def __init__(self):
        self.__password = ""
    def set_password(self,pwd):
        if len(pwd) >= 4:
            self.__password = pwd
            print("password set successfully...")
        else:
            print("password must be least 4 characters..")
            
    def unlock(self):
        while True:
            pwd = input("enter password here:----")
            if pwd == self.__password:
                print("mobile unlocked..")
                break
            else:
                print ("wrong password try again ..")
        
    def change_password(self,old_pwd,new_pwd):
        if old_pwd == self.__password:
            if len(new_pwd) >= 4:
                self.__password = new_pwd
                print("password changed successfully...")
            else:
                print("password must be least 4 characters..")
        else:
                print("old_pwd is incorrect")

D = Mobile()

pwd = input("enter password here:----")

D.set_password(pwd)

D.unlock()

old_pwd = input("enter old  password here:----")
new_pwd = input("enter new  password here:----")
D.change_password(old_pwd,new_pwd)

D.unlock()

class Employee:
    def __init__(self):
        self.__salary = 0
        self.__designation = ""
    def  set_salary (self,salary):
        if salary >0:
            self.__salary = salary
            print ("salary updated successfully...")
        else:    
            print("salary must be grater than 0")
    def get_salary(self):
        return self.__salary
    def set_designation(self,role):
        valid_roles = ("Manager", "Developer", "HR", "Analyst")
        
        if role in valid_roles:
            self.__designation = role
            print("designation update successfully...")
        else:
            print("invalid role")
            
    def get_designation(self):
        return self.__designation
        
    def increment_salary(self,percent):
        if percent >=30:
            print("salary increment percent do not exceed 30")
        elif percent <=0:
            print ("invalid increment percentage")
        else:
            increment = (self.__salary * percent) / 100
            self.__salary += increment
            print("salary increment updated successfully..")
E = Employee()

salary = float(input("enter salary here:---"))
E.set_salary(salary)

role = input("enter your designation here:---")
E.set_designation(role)

increament = float(input("enter increment percent here:---"))
E.increment_salary(increament)

print("current salary", E.get_salary())
print("designation",E.get_designation())

            
            