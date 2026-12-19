class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def calculate_salary(self):
        return self.salary

    def display_info(self):
        print("Name:", self.name)
        print("Salary:", self.calculate_salary())


class FullTimeEmployee(Employee):
    def calculate_salary(self):
        return self.salary + (self.salary * 0.20) + 2000


class PartTimeEmployee(Employee):
    def __init__(self, name, rate, hours):
        super().__init__(name, 0)
        self.rate = rate
        self.hours = hours

    def calculate_salary(self):
        return self.rate * self.hours


class Intern(Employee):
    def calculate_salary(self):
        return self.salary * 0.8


e1 = FullTimeEmployee("Rahul", 20000)
e2 = PartTimeEmployee("Aman", 200, 50)
e3 = Intern("Priya", 10000)

employees = [e1, e2, e3]

total = 0

for e in employees:
    e.display_info()
    total += e.calculate_salary()

print("Total Expenditure:", total)