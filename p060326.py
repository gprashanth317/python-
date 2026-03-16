# Loops in python

#breake in while loop

n=(1,4,9,16,25,36,49,64,81,100,36)
x=36
i=0
while i<len(n):
    if(n[i]==x):
        print("found at idx: ",i)
        break
    else:
        print("funding...")
    i=i+1

#continue in while loop
i=0
while i<=5:
    if (i==3):
        i=i+1
        continue
    print(i)
    i=i+1 