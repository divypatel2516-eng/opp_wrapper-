'''Python 3.14.5 (tags/v3.14.5:5607950, May 10 2026, 10:43:50) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.'''

 
 '''class Person:
     def __init__(self, name, age):
         self.__name = name
         self.__age = age
 
     def get_name(self):
         return self.__name
 
     def get_age(self):
         return self.__age
 
     def show_details(self):
         print("Person Details:")
         print("Name:", self.__name)
         print("Age:", self.__age)'''
 
 
 class Employee(Person):
     def __init__(self, name, age, employee_id, salary):
         super().__init__(name, age)
         self.__employee_id = employee_id
         self.__salary = salary
 
     def get_employee_id(self):
         return self.__employee_id
 
     def get_salary(self):
         return self.__salary
 
     def show_details(self):
         print("Employee Details:")
         print("Name:", self.get_name())
        print("Age:", self.get_age())
        print("Employee ID:", self.__employee_id)
        print("Salary: $" + str(self.__salary))


class Manager(Employee):
    def __init__(self, name, age, employee_id, salary, department):
        super().__init__(name, age, employee_id, salary)
        self.__department = department

    def show_details(self):
        print("Manager Details:")
        print("Name:", self.get_name())
        print("Age:", self.get_age())
        print("Employee ID:", self.get_employee_id())
        print("Salary: $" + str(self.get_salary()))
        print("Department:", self.__department)


class EmployeeManagementSystem:
    """Wrapper class for the menu and object management."""

    def __init__(self):
        self.person = None
        self.employee = None
        self.manager = None

    def create_person(self):
        name = input("\nEnter Name: ")
        age = int(input("Enter Age: "))
        self.person = Person(name, age)
        print("\nPerson created with name:", name, "and age:", str(age) + ".")

    def create_employee(self):
        name = input("\nEnter Name: ")
        age = int(input("Enter Age: "))
        employee_id = input("Enter Employee ID: ")
        salary = float(input("Enter Salary: "))
        self.employee = Employee(name, age, employee_id, salary)
        print("\nEmployee created with name:", name + ",", "age:", str(age) + ",")
        print("ID:", employee_id + ",", "and salary: $" + str(salary) + ".")

    def create_manager(self):
        name = input("\nEnter Name: ")
        age = int(input("Enter Age: "))
        employee_id = input("Enter Employee ID: ")
        salary = float(input("Enter Salary: "))
        department = input("Enter Department: ")
        self.manager = Manager(name, age, employee_id, salary, department)
        print("\nManager created with name:", name + ",", "age:", str(age) + ",")
        print("ID:", employee_id + ",", "salary: $" + str(salary) + ",",
              "and department:", department + ".")

    def show_details(self):
        print("\nChoose details to show:")
        print("1. Person")
        print("2. Employee")
        print("3. Manager")
        choice = input("Enter your choice: ")

        if choice == "1":
            if self.person:
                print()
                self.person.show_details()
            else:
                print("\nPerson has not been created yet.")
        elif choice == "2":
            if self.employee:
                print()
                self.employee.show_details()
            else:
                print("\nEmployee has not been created yet.")
        elif choice == "3":
            if self.manager:
                print()
                self.manager.show_details()
            else:
                print("\nManager has not been created yet.")
        else:
            print("\nInvalid choice.")

    def menu(self):
        print("--- Python OOP Project: Employee Management")
        print("System ---")

        while True:
            print("\nChoose an operation:")
            print("1. Create a Person")
            print("2. Create an Employee")
            print("3. Create a Manager")
            print("4. Show Details")
            print("5. Exit")

            choice = input("\nEnter your choice: ")

            try:
                if choice == "1":
                    self.create_person()
                elif choice == "2":
                    self.create_employee()
                elif choice == "3":
                    self.create_manager()
                elif choice == "4":
                    self.show_details()
                elif choice == "5":
                    print("\nExiting the system. All resources have been")
                    print("freed.")
                    print("\nGoodbye!")
                    break
                else:
                    print("\nInvalid choice. Please select 1 to 5.")
            except ValueError:
                print("\nPlease enter a valid number for age or salary.")

            if choice != "5":
                print("\n--- Choose another operation ---")


if __name__ == "__main__":
    app = EmployeeManagementSystem()
