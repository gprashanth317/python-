a=[1,2,56,3,8,45,55]
l=len(a)
#max=a[0]
for i in range (0,l):
    for j in range(i,l):
        if (a[i]>a[j]):
            temp=a[i]
            a[i]=a[j]
            a[j]=temp
print(a[l-1])