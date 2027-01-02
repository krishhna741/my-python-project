'''VIDEO PRACTICE..'''

# class car:

#     a = 12    # attribute

#     def hello():             #Method
#         print("Hello World")

# print(car.a)    #access attribute inside the class.

# car.hello()     #access method inside the class.


'''----------------------'''

# class bag:

#     name = "BagCop"

#     def details(self):
#         print("this is a company which create a bags.")

# reebok = bag()  # creating object.
# campus = bag()

# print(bag.name)   # access attribute inside the class 
# print(reebok.name)  #access through the object 
# print(campus.name)  #access through the object 

# reebok.details()


'''-----------------------'''

''' Constructor are use to provide the arguments like maretial, zip, pockets etc '''

# class bags:

#     def __init__(self, material, zips, pockets):   #self taking the loaction of the object varible
#         self.material = material
#         self.zips = zips
#         self.pockets = pockets

# reebok = bags("lether", "5", "4")
# campus = bags("polister", "4", "3")

# print(campus.zips)


'''Attributes and Methods-----------'''
'''type of attributes'''

# class animal:
#     a = 12  # class attributes.

#     def __init__(self, name):
#         self.name = name     #instance/object attribute.

#     def hello(self):   #instance/object method: which capture the location of object.
#         print(f"How are you my name kis{self.name}")

#     @classmethod
#     def details(cls):  #now this function makes a class method: which capture the location of class
#         print(f"GM {cls.a}")


#     @staticmethod
#     def speak():
#         print("This is static method which is not target anyone.")

# obj = animal("lion")
# print(obj.name)

# obj.details()



"""----- INHERITANCE ----"""
'''1. Single Inheritance'''

# class animal:
#     def __init__(self, name):
#         self.name = name

#     def details(self):
#         print(f"Hello my name is {self.name}")

# class Human(animal):
#     pass

# obj1 = animal("lion")

# obj2 = Human("Krishna")

# obj2.details()
# obj1.details()


'''--------------------'''

# class bagfactory:
#     def __init__(self, material, zips, pockets):
#         self.material = material
#         self.zips = zips
#         self.pockets = pockets

#     def details(self):
#         print("Your bag details are:- ")
#         print(self.material)        
#         print(self.zips)        
#         print(self.pockets)

# class reebok(bagfactory):
#     def __init__(self, material, zips, pockets, color):
#         super().__init__(material, zips, pockets)  
#         self.color =color      

#     def details(self):
#         print(self.color)
#         return super().details()

# bag1 = bagfactory("lether", 4, 2)
# bag2 = reebok("polister", 5, 4, "blue")


# print(bag1.material)
# print("------------")
# bag2.details()

'''---------------------------------'''

# class Animal:

#     def eat(self):
#         print("Animal is eating")


# class Dog(Animal):

#     def bark(self):
#         print("Dog is barking")


# d = Dog()

# d.eat()   # Parent method
# d.bark()  # Child method

'''2. Multiple Inheritance'''

# class bagfactory:
#     def __init__(self, material, zips, pockets):
#         self.material = material
#         self.zips = zips
#         self.pockets = pockets

#     def details(self):
#         print("Your bag details are:- ")
#         print(self.material)        
#         print(self.zips)        
#         print(self.pockets)

# class reebok(bagfactory):
#     def __init__(self, material, zips, pockets, color):
#         super().__init__(material, zips, pockets)  
#         self.color =color      

#     def details(self):
#         print(self.color)
#         return super().details()

# class campus(bagfactory):
#     def __init__(self, material, zips, pockets, type):
#         super().__init__(material, zips, pockets)
#         self.type =type

#     def details(self):
#         print(self.type)
#         return super().details()

# bag1 = bagfactory("lether", 4, 2)
# bag2 = reebok("polister", 5, 4, "blue")
# bag3 = campus("sythetic_Lether",6, 3,"Gym")



# print(bag1.material)
# print("------------")
# bag2.details()
# print("------------")
# bag3.details()

# class Father:

#     def skills1(self):
#         print("Father: Driving")


# class Mother:

#     def skills2(self):
#         print("Mother: Cooking")


# class Child(Father, Mother):

#     def skills3(self):
#         print("Son: Dancing")


# c = Child()
# m = Mother()

# c.skills1()
# c.skills2()
# c.skills3()
# m.skills2()

'''3. Multilevel Inheritance'''

# class animal:
#     def __init__(self, name):
#         self.name = name

# class human:
#     def __init__(self,id):
#         self.id = id

# class robot(human, animal):
#     def __init__(self, id, name):
#         human.__init__(self,id)
#         animal.__init__(self,name)

# obj = robot(13, "Krishh")

# print(obj.name)
# print(obj.id)

'''-------------------------------------------'''

# class Grandfather:

#     def house(self):
#         print("Grandfather has a house")


# class Father(Grandfather):

#     def car(self):
#         print("Father has a car")


# class Child(Father):

#     def bike(self):
#         print("Child has a bike")


# c = Child()

# c.house()
# c.car()
# c.bike()


'''4. Hierarchical Inheritance'''

# class Animal:

#     def eat(self):
#         print("Animal is eating")


# class Dog(Animal):

#     def bark(self):
#         print("Dog is barking")


# class Cat(Animal):

#     def meow(self):
#         print("Cat is meowing")


# d = Dog()
# c = Cat()

# d.eat()
# d.bark()

# c.eat()
# c.meow()

'''5. Hybrid Inheritance'''

# class A:

#     def showA(self):
#         print("Class A")


# class B(A):

#     def showB(self):
#         print("Class B")


# class C(A):

#     def showC(self):
#         print("Class C")


# class D(B, C):

#     def showD(self):
#         print("Class D")


# obj = D()

# obj.showA()
# obj.showB()
# obj.showC()
# obj.showD()

"""-------- POLYMORPHISM -------"""

# class animal:
#     def speak(self):
#         print("animal not speak")

# class human:
#     def speak(self):
#         print("We are human I can speak")

# obj1 = animal()
# obj2 = human()

# obj1.speak()
# obj2.speak()


'''Type of Polymorphism'''

'''overriding'''

# class animal:
#     def __init__(self, name):
#         self.name = name

#     def details(self):
#         print(f"your name is {self.name}")

# class human(animal):
#     def __init__(self, name):
#         super().__init__(name)

#     def details(self):
#         print(f"name is {self.name}")

# obj = human("krishh")

# print(obj.name)
# obj.details()  #they always call the child class function override the function of parent class.


'''Method overloading'''

# class hello:
#     def speak(self, a):
#         print(f"How are you {self.a}")

#     def speak(self, a, b):
#         print(f"How are you")

'''----------------------------------------------------------- '''

# class dog:

#     def sound(self):
#         print("Bark")

# class cat:

#     def sound(self):
#         print("meow")

# class cow:

#     def sound(self):
#         print("moo")

# animal = [dog(), cat(), cow()]

# for i in animal:
#     i.sound()

"""----- Encapsulation -----"""

# class BankAccount:

#     def __init__(self, balance):
#         self.__bal = balance

#     def deposit(self, amount):
#         self.__bal += amount

#     def withdrow(self, amount):
#         self.__bal -= amount

#     def show_balance(self):
#         print(self.__bal)


# account = BankAccount(1000)

# account.deposit(500)
# account.withdrow(150)
# account.show_balance()


"""----- 9. Abstraction ----"""

from abc import ABC, abstractmethod

class enforce(ABC):

    @abstractmethod
    def EnginStart():
        pass


class Bike(enforce):
    def EnginStart():
        pass
    

class Car(enforce):
    def EnginStart():
        pass

class Truck(enforce):
    def EnginStart():
        pass


obj1 = Bike()
obj1 = Car()
obj1 = Truck()

'''------------------------------------------------'''

# from abc import ABC, abstractmethod

# class Animal(ABC):

#     @abstractmethod
#     def sound(self):
#         pass


# class Dog(Animal):

#     def sound(self):
#         print("Bark")


# d = Dog()
# d.sound()

'''EXample'''
# from abc import ABC, abstractmethod


# class Car(ABC):

#     @abstractmethod
#     def start(self):
#         pass


# class BMW(Car):

#     def start(self):
#         print("BMW starts with push button")


# class Audi(Car):

#     def start(self):
#         print("Audi starts with key")


# car1 = BMW()
# car2 = Audi()

# car1.start()
# car2.start()

'''Example'''

# from abc import ABC, abstractmethod


# class Payment(ABC):

#     @abstractmethod
#     def pay(self, amount):
#         pass


# class UPI(Payment):

#     def pay(self, amount):
#         print(f"Paid Rs.{amount} using UPI")


# class CreditCard(Payment):

#     def pay(self, amount):
#         print(f"Paid Rs.{amount} using Credit Card")


# class PayPal(Payment):

#     def pay(self, amount):
#         print(f"Paid Rs.{amount} using PayPal")


# p1 = UPI()
# p2 = CreditCard()
# p3 = PayPal()

# p1.pay(500)
# p2.pay(1000)
# p3.pay(2000)

'''practice'''


# from abc import ABC, abstractmethod


# class Employee(ABC):

#     @abstractmethod
#     def work(self, name):
#         pass


# class Developer(Employee):

#     def work(self, name):
#         print(f"Developer {name} developed software")


# class Designer(Employee):

#     def work(self, name):
#         print(f"Designer {name} designed software")


# d1 = Developer()
# d2 = Designer()

# employees = [d1, d2]

# for emp in employees:
#     emp.work("Rahul")



"""---- 10. Instance variable vs Class variable ----"""

# class BankAccount:
    
#     # Class Variable
#     bank_name = "SBI"

#     def __init__(self, name, balance):

#         # Instance Variables
#         self.name = name
#         self.balance = balance

# a1 = BankAccount("Krishna", 5000)
# a2 = BankAccount("Arun", 10000)

# print(a1.name, a1.balance, a1.bank_name)
# print(a2.name, a2.balance, a2.bank_name)

'''practice'''
# class Employee:

#     company = "Google"

#     def __init__(self, name, salary, dept):
#         self.name = name
#         self.salary = salary
#         self.dept = dept

# e1=Employee("Krishna", 150000, "HR-dept")
# e2=Employee("Rohit", 80700, "Account-dept")
# e3=Employee("Vikram", 67000, "Test-dept")

# Employee.company = "Microsoft"

# print(e1.name, e1.salary, e1.dept, e1.company)
# print(e2.name, e2.salary, e2.dept, e2.company)
# print(e3.name, e3.salary, e3.dept, e3.company)

""" 3 Types of Methods """
'''Instance Method'''
# class Employee:

#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary

#     # Instance Method
#     def show_details(self):
#         print("Name:", self.name)
#         print("Salary:", self.salary)


# e1 = Employee("Krishna", 150000)
# e2 = Employee("Rohit", 80000)

# e1.show_details()
# e2.show_details()

''' Class Method '''
# class Employee:

#     company = "Google"

#     def __init__(self, name):
#         self.name = name

#     # Class Method
#     @classmethod
#     def change_company(cls, new_company):
#         cls.company = new_company


# e1 = Employee("Krishna")
# e2 = Employee("Rohit")

# print(Employee.company)

# Employee.change_company("Microsoft")

# print(e1.name)
# print(e1.company)
# print(e2.name)
# print(e2.company)

'''3. Static Method'''

# class Employee:

#     # Static Method
#     @staticmethod
#     def calculate_bonus(salary):
#         bonus = salary * 0.10
#         return bonus


# print(Employee.calculate_bonus(100000))

'''All method in one '''

# class Employee:

#     # Class Variable
#     company = "Google"

#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary

#     # 1. Instance Method
#     def show_details(self):
#         print("Name:", self.name)
#         print("Salary:", self.salary)

#     # 2. Class Method
#     @classmethod
#     def change_company(cls, company):
#         cls.company = company

#     # 3. Static Method
#     @staticmethod
#     def calculate_bonus(salary):
#         return salary * 0.10


# e1 = Employee("Krishna", 150000)

# # Instance Method
# e1.show_details()

# # Class Method
# Employee.change_company("Microsoft")
# print(Employee.company)

# # Static Method
# print(Employee.calculate_bonus(150000))

''' Practice '''

# class Employee:

#     # Class Variable
#     company = "Google"

#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary

#     # 1. Instance Method
#     def show_details(self):
#         print("Name:", self.name)
#         print("Salary:", self.salary)

#     # 2. Class Method
#         @classmethod
#         def change_company(cls, company):
#             cls.company = company
    
#         # 3. Static Method
#         @staticmethod
#         def is_eligible(salary):
#             if salary >= 30000:
#                 return True
#             else:
#                 return False
            
# e1 = Employee("Krishna", 150000)
# e2 = Employee("Vinod", 86000)

# # Instance Method
# e1.show_details()

# # Class Method
# Employee.change_company("Microsoft")
# print(Employee.company)

# # Static Method
# print(e2.salary)


""" Dunder Method in python """

# class numbers:
#     def __init__(self, num):
#         self.num = num 

#     def __add__(self, other):
#         return self.num + other.num

#     def __eq__(self, value):
#         return self.num == value.num

# num1 = numbers(30)
# num2 = numbers(30)

# print(num1 + num2)

# print(num1 == num2)

         
'''simple example --------'''

# a = 12 

# print(type(a))
# print(dir(a))

# a = 12
# b = 15
# print(a+b)
# print(dir(a+b))
