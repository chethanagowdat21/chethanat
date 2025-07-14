rows=int(input("enter the number of rows : "))
cols=int(input("enter the number of columns : "))
print("enter the number of  elements : ")
matrix = []
for i in range(rows):
    row=[]
    for j in range(cols):
        val=int(input(f"matrixs[{i}][{j}]:"))
        row.append(val)
    matrix.append(row)
transpose=[]
for j in range(cols):
    row=[]
    for i in range(rows):
        row.append(matrix[i][j])
    transpose.append(row)
print("matrix is : ")
for row in matrix:
    print(row)
print("transpose matrix is : ")
for row in transpose:
    print(row)