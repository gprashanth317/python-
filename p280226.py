x=int(input("enter rhe number: "))
y=0
while x!=0:
    y=y+1
    x=x//10
print("no.of numbers in number is: ",y)

#Identity operator(is):

a=10
b=10
if a is b:
    print("both are same numbers")
else:
    print("both are different numbers")


# membership Operator(in):

a="prashanth"
b="r"
if b in a:
    print("yes")
else:
    print("no")