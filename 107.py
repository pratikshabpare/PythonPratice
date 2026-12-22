# class Student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
#     def display(self):
#         print("Name:",self.name)    
#         print(self.marks)
# student=Student("PRati",34)
# student.display()
# class Employee:
#     def __init__(self,name,employee_id,salary):
#         self.employee_id=employee_id
#         self.salary=salary
#     def display_details(self):
#         print(self.employee_id)
#         print(self.salary)
# emp=Employee(3,53500)
# emp.display_details()
n=5
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end="")
    for k in range(2 * i -1):
        print("*",end="")
    print()
for i in range(n-1,0,-1):
    for j in range(n-i):
        print(" ",end="")
    for k in range(2 * i -1):
        print("*",end="")
    print()