# # file I/O (input/output) in python

# re=open("p090326.txt","r")
# d=re.read()
# print(d)
# l=re.readline()
# print(l) 
# re.close()

# wr=open("p090326.txt","w")
# w=wr.write("mallappa")
# print(w)
# wr.close()

# # with syntax

# with open("p090326.txt","r") as f:
#     d=f.read()
#     print(d)

# # for deleting file
# import os
# os.remove("filename") #it will delet flie

def check_for_line(word):
   # word="learning"
    data=True
    line_no=1
    with open("p090326.txt","r") as f:
        while data:
            data=f.readline()
            if (word in data):
                print(line_no)
                return
            line_no +=1
    return -1

check_for_line("learning")