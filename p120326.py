#Polymorphism:  using same operator for different datatype 
# a+b "here we add the numbers"
# "prashanth" + "gondel"  here we add strings
# [1,2,3] + [4,5,6] here we add arrays

class Complex:
    def __init__(self,real,img):
        self.real=real
        self.img=img
    
    def showNumber(self):
        print(self.real,"i +", self.img, "j")

    def __add__(self,num2):              # it is called dunder functions
        newReal=self.real+num2.real
        newImg=self.img+num2.img
        return Complex(newReal,newImg)
    
num1=Complex(1,3)
num1.showNumber()
num2=Complex(4,6)
num2.showNumber()
num3=num1+num2
num3.showNumber()