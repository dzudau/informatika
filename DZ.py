
class Student:
    def __init__(self, name, age, avg_grade):
        self.id = id(self)
        self.name = name
        self.age = age
        self.avg_grade = avg_grade

    def info(self):
        print(self.name, self.age, self.avg_grade)

class Rectangle:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def area(self):
        ans1 = self.a * self.b
        print(ans1)

    def perimeter(self):
        ans2 = (self.a + self.b) * 2
        print(ans2)


class BankAcc:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self):
        amount = int(input(""))
        self.balance += amount
        print(self.balance)

    def withdraw(self):
        amount = int(input(""))
        if amount > self.balance:
            print("net")
        else:
            self.balance -= amount
            print(self.balance)

    def check_balance(self):
        print(self.balance)


class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def is_long(self):
        if self.pages >= 300:
            print("True")
        else:
            print("False")

class Avto:
    def __init__(self, speed, brand):
        self.brand = brand
        self.speed = speed

    def accelerate(self):
        self.speed += 10
        print("", self.speed)

    def brake(self, value):
        self.speed -= value
        if self.speed < 0:
            self.speed = 0
        print(self.speed)

class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        print("Гав")

    def human_age(self):
        print(self.age * 7)

class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def total_price(self):
        print(self.price * self.quantity)

    def apply_discount(self, percent):
        self.price *= (1 - percent / 100)
        print(self.price)

class Teacher:
    def __init__(self, name, subject):
        self.name = name
        self.subject = subject

    def teach(self, student):
        print(f"Учитель {self.name} учит {student.name}")

class Studentgandonia:
    def __init__(self, name, student_class):
        self.name = name
        self.student_class = student_class

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius ** 2

    def circumference(self):
        return 2 * 3.14 * self.radius



class TaskList:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        task = input()
        self.tasks.append(task)

    def remove_task(self, task):
        if task in self.tasks:
            self.tasks.remove(task)

    def show_tasks(self):
        print("Список задач:")
        for t in self.tasks:
            print("-", t)

student = Student("Ира", 17, 4)
rect = Rectangle(5, 10)
acc1 = BankAcc("Ира", 0)
book1 = Book("аватар", "гений", 10000)
car1 = Avto(60, "Toyota")
dog1 = Dog("Алабай", 3)
product1 = Product("яблоко", 4, 2)
teacher1 = Teacher("Иван Иванов", "Математика")
school_student1 = Studentgandonia("Оля", "10А")
circle1 = Circle(5)
tasks = TaskList()

student.info()
rect.area()
acc1.check_balance()
book1.is_long()
car1.accelerate()
car1.brake(20)
dog1.bark()
dog1.human_age()
product1.total_price()
teacher1.teach(school_student1)
print(circle1.area())
print("поставьте 5 я старался(из 5)")