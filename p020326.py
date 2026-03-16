rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

# Initialize matrices
A = []
B = []
C = []

# Input Matrix A
print("Enter elements of Matrix A:")
for i in range(rows):
    row = []
    for j in range(cols):
        element = int(input())
        row.append(element)
    A.append(row)

# Input Matrix B
print("Enter elements of Matrix B:")
for i in range(rows):
    row = []
    for j in range(cols):
        element = int(input())
        row.append(element)
    B.append(row)

# Add matrices
for i in range(rows):
    row = []
    for j in range(cols):
        row.append(A[i][j] + B[i][j])
    C.append(row)

"""#diaplay A matrix
print("A matrix: ")
for i in range(rows):
    for j in range(cols):
        print(A[i][j],end=" ")
    print()

#display B matrix
print("b matrix: ")
for i in range(rows):
    for j in range(cols):
        print(B[i][j],end=" ")
    print()"""

# Display result
print("Resultant Matrix:")
for i in range(rows):
    for j in range(cols):
        print(C[i][j], end=" ")
    print()