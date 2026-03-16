# to delete object we use key word key 
class Student:
    def __init__(self,name):
        self.name=name

s1=Student("prashanth")
print(s1.name)
del s1.name
print(s1.name)

#private attributes and methods

class Person:
    __name="prashanth"

    def __hello(self):      # we cannot call this method because it has double underscore it means private
        print("hello person")  # we cannot print this method because it has double underscore it means private
    
    def welcome(self):     # but we can above method by using new method
        self.__hello()     # but we can above method by using new method
p1=Person()
print(p1.welcome())

# Inheritance 
#it is also single inheritance
class Car:
    color="black"
    @staticmethod
    def start():
        print("car started")
    @staticmethod
    def stop():
        print("car stoped")

class ToyotaCar(Car):
    def __init__(self,name):
        self.name=name
car1=ToyotaCar("fortuner")
car2=ToyotaCar("prius")
print(car1.name)  # we can print all car1,car2, black because in 2 class we mentioned 1st class name

# multi-level inheritance

class Car:
    color="black"
    @staticmethod
    def start():
        print("car started")
    @staticmethod
    def stop():
        print("car stoped")

class ToyotaCar(Car):
    def __init__(self,brand):
        self.brand=brand

class Fortuner(ToyotaCar):
    def __init__(self,type):
        self.type=type

car1=Fortuner("diesel")
car2=ToyotaCar("fortuner")
print(car2.brand)
print(car1.type)
print(car1.start())

# Multiple Inheritance

class A:
    varA="welcome A"
class B:
    varB="welcome B"
class C(A,B):
    varC="welcome C"
    
c1=C()
print(c1.varC)
print(c1.varB)
print(c1.varA)

# Super method

class Car:
    def __init__(self,type):
        self.type=type
    @staticmethod
    def start():
        print("car started")
    @staticmethod
    def stop():
        print("car stoped")

class ToyotaCar(Car):
    def __init__(self,name,type):
        self.name=name
        super().__init__(type)   # by using super we can call class car
        super().start()          # by using super we can call class car
        
car1=ToyotaCar("prius","diesel")
print(car1.name,car1.type)
