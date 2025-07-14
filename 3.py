l1=int(input("enter the number of elements in list1 : "))
print("enter the elements of list1 : ")
list1=[]
for i in range(l1):
    val=int(input())
    list1.append(val)
l2=int(input("enter the number of elements in list1 : "))
print("enter the elements of list2 : ")
list2=[]
for i in range(l2):
    val=int(input())
    list2.append(val)
common=0
checked=[]
for element in list1:
    if element in list2 and element not in checked:
        common+=1
        checked.append(element)
print("numbers of common elements:",common)