rows1=int(input("enter the number of rows for matrix A : "))
cols1=int(input("enter the number of columns for matrix A : "))
A=[]
for i in range(rows1):
    rows=[]
    for j in range(cols1):
        vals=int(input(f"A[{i}][{j}]:"))
        rows.append(vals)  
    A.append(rows)
rows2=int(input("enter the number of rows for matrix B : "))
cols2=int(input("enter the number of columns for matrix B : "))
B=[]
for i in range(rows2):
    rows=[]
    for j in range(cols2):
        vals=int(input(f"B[{i}][{j}]:"))
        rows.append(vals)  
    B.append(rows)
if cols1!=rows2:
    print("error : cannot be multiplied")
else:
    res=[]
    for i in range(rows1):
        rows=[]
        for j in range(cols2):
            sum=0
            for k in range(cols1):
                sum+=A[i][k]*B[k][j]
            rows.append(sum)
        res.append(rows)
print("product of matrix A and B is :")
for rows in res:
 print(rows)