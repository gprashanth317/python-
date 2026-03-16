# functions
def sum(a,b):
    s=a+b
    print(s)
    return s

sum(2,4)
sum(1,2)

#example
import math
def facto(a):
    f=math.factorial(a)
    print(f)
    return f
facto(int(input("enter the number")))

#recursive function

def show(a):
    if(a<0):
        return
    print(a)
    show(a-1)
show(5)

#Example
def fact(n):
    if (n==0 or n==1):
        return 1
    else:
        return n*fact(n-1)
print(fact(5))

def p_list(list,idx=0):
    if(idx==len(list)):
        return
    print(list[idx])
    p_list(list,idx+1)
    
fruits=["mango","banana","apple"]
p_list(fruits)