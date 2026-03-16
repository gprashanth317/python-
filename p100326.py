#OOPs in python

class Student:         #class name should be start with capital letter
    name="prashanth"
    marks=95

s1=Student()
print(s1.name)
print(s1.marks)

#__init__ function :

class Student:
    def __init__(self,fullname,marks):                  #in brakets can give self or any other word(eg w1) and any other name(eg w2)
        self.name=fullname                    #to store word have to give self or (w1).any other name(eg w3) and it will store in preveis word(w1)
        self.marks=marks 
        print("adding new student in Database")

s1=Student("prashanth",90)
print(s1.name,s1.marks)          #while printing have to give object.word name(w3)

# methods:

class Student:
    def __init__(self,fullname,marks):
        self.name=fullname
        self.marks=marks 
    
    def welcome(self):
        print("welcome to chennai",self.name)  #we can print name to by accessing self

s1=Student("prashanth",90)
s1.welcome()
print(s1.marks)

#Abstraction in python :Abstraction means it doesnot show unnecessary things

class Car:
    def __init__(self):
        self.acc=False    #this are unnecessary things
        self.brk=False    #this are unnecessary things
        self.clutch=False  #this are unnecessary things

    def start(self):
        self.acc=True    #this are unnecessary things
        self.acc=True   #this are unnecessary things
        print("car started")

car1=Car()
car1.start()   # while printing it doesnot show unnecessary things

# Encapsulation in python : Encapsulation means wrapping data and function into a single unit(object)

#example of OOPs 
class Calculator:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    
    def add(self):
        print("addition ", self.a ,"and",self.b ,"is: ", self.a+self.b)
    def sub(self):
        print("addition ", self.a ,"and",self.b ,"is: ", self.a-self.b)
    def mul(self):
        print("addition ", self.a ,"and",self.b ,"is: ", self.a*self.b)
    def div(self):
        print("addition ", self.a ,"and",self.b ,"is: ", self.a/self.b)

x=int(input("enter the 1st number: "))
y=int(input("enter the 2nd number: "))
s1=Calculator(x,y)
s1.add()
s1.sub()
s1.mul()
s1.div()