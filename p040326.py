# Dictionary

x={
    "surname":"gondel",   #surname is key and gonel is value
    "name":"prashanth",
    "subjects":["python","c"],
    "grade":("A","B"),
    "age":21
}
print(x)
print(x["name"]) # to print single key value
print(x["age"])  # to print single key value
print(len(x))  # to print length
x["name"]="mallappa"  #to assign new value
x["adult"]=True  # to create new key value
print(x)

#nested dictionary

student={
    "name":"prashanth",
    "subject":{
        "phy":97,
        "chem":98,
        "math":95
    }
}
print(student) # it prints total dictionary
print(student["subject"])  #it prints subjects present in student dictionary
print(student["subject"]["phy"])  #it phy marks only
print(list(student))  #to change dictionary to list

#dictionary methodes

print(student.keys())  # it prints all the keys
print(student.values()) # it prints all values
print(student.items())  # it prints in tuple form eg:("student","prashanth")
p=list(student.item())
print(p[0])  # it prints first key and value when dict is in list form
print(student.get("key"))  #give the value present at that key
student.update({"city":"hyd"}) 
print(student) # it will add city

#sets in python

x={1,2,3,3,3,4,4,4,5,5,6,6,7}
x2={4,7}
print(x)  #it print as {1,2,3,4,5,6,7} won,t print duplicat values
x.add(9)  #it will add 9
x.remove(9)  # it will remove 9
x.clear()  # it clear total set
x.pop()  # it randomly remove any element
x.union(x2)  # it will print all elements expect duplicate elements
x.intersection(x2)  #it print all common elements present in both sets