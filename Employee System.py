class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
    def display(self):
        print(f"Employee:{self.name}")
        print(f"salary:{self.salary}")

emp1 =Employee('Charan',"61000")
emp2= Employee("praveen","66000")
emp1.display()
emp2.display()