# if else conditions

x=int(input("enter your age: "))
if (x>=18 & x<21):
    print("u r eligible for vote and not eligible for nomination")
elif (x>=21):
    print("u r eligible for vote and nomination")
else:
    print("u r not eligible")

# for loop condition

x=int(input("enter the number"))
for i in range(1,x+1):
    for j in range(0,x-i):
        print(" ",end=" ")
    for k in range(0,2*i-1):
        print("*",end=" ")
    print()