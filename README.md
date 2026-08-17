PR. 5 - OOP Wrapper

Employee Management System

Introduction

This is a simple Python OOP practical for creating and displaying
information about a Person, Employee and Manager. The program uses a
menu so the user can perform each operation from one place.

Objectives

• Create classes and objects.
• Use constructors.
• Use inheritance.
• Demonstrate encapsulation with private attributes.
• Use super().
• Demonstrate method overriding.
• Use a wrapper/controller class.
• Build a menu-driven console program.

Classes

Person: Base class containing name and age.

Employee: Inherits from Person and adds employee ID and salary.

Manager: Inherits from Employee and adds department.

EmployeeManagementSystem: Wrapper class responsible for the menu,
user input and storing the created objects.

OOP Concepts Used

Class and Object: Objects are created from Person, Employee and
Manager.

Inheritance:

```text
Person
  |
Employee
  |
Manager
```

Encapsulation: Important attributes use double underscores, such as
self.__salary.

Constructor: Each class uses __init__() to initialize its data.

super(): Child classes call the parent constructor with super().

Method Overriding: Employee and Manager provide their own
show_details() methods.

Wrapper: EmployeeManagementSystem controls the program flow and
keeps the menu separate from the data classes.

Menu

```text
1. Create a Person
2. Create an Employee
3. Create a Manager
4. Show Details
5. Exit
```

Assumptions

1. Name, employee ID and department are entered as text.
2. Age is a whole number.
3. Salary is entered as a number.
4. One object of each type is stored at a time.
5. Details can be displayed only after the corresponding object exists.
6. The program is intended for Python 3 and can be run in IDLE.
7. The salary is displayed with $ to follow the supplied sample output.

Sample Input

Person:

```text
John Doe
30
```

Employee:

```text
Jane Smith
28
E123
50000
```

Manager:

```text
Alice Johnson
40
M456
80000
Sales
```

Sample Results

```text
Person created with name: John Doe and age: 30.

Employee created with name: Jane Smith, age: 28,
ID: E123, and salary: $50000.0.

Manager created with name: Alice Johnson, age: 40,
ID: M456, salary: $80000.0, and department: Sales.
```

For Show Details -> Employee:

```text
Employee Details:
Name: Jane Smith
Age: 28
Employee ID: E123
Salary: $50000.0
```

Exit:

```text
Exiting the system. All resources have been
freed.

Goodbye!
```
