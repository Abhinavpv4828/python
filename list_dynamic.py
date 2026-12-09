l=[]
i=0
while True:
    num=int(input("Enter a value: "))
    l.insert(i,num)
    i=i+1
    print("Do you wish to continue")
    print("press 1.Yes, 2.No :")
    choice=int(input())
    if choice==1:
        continue
    else:
        break
print(l)

l1=[10,20,30]
print(l1)
print(type(l1))

l2=[10,11.9,"sandesh"]
print(l2)
print(len(l2))
print(type(l2))