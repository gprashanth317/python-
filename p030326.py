# list in python
# marks1=94
# marks2=85
# marks3=64
# marks4=76
 
marks=[94,85,64,76]

print(len(marks))
print(marks[0:2])  #slicing

marks.append(60)   #for adding a number
print(marks)

marks.sort()  #for assecnding order
print(marks)

marks.sort(reverse=True)   #for decending order
print(marks)  

marks.reverse()  #for reversing the list
print(marks)

marks.insert(1,80)  # for inserting an number at particular index
print(marks)

marks.remove(3)  #for removing element
print(marks)

marks.pop(0)  #removes elements present at index
print(marks)

#tuple in python

t=(1,4,2,3,4,5,4)
print(len(t))
print(t[0:3])

print(t.index(3))  #it gives index of element 3
print(t.count(4))  #it counts how many times 4 is repeated