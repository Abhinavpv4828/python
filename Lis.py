l=[]
# for i in range(5):
#     n=int(input("Enter numbers : "))
#     l.append(n) or l.insert(i,n)
# print(l)
#for i in l:
#    print(i)


i=0
while i!=5:
    n=int(input("Enter numbers : "))
    l.insert(i,n) #or l.append(n)
    i=i+1
print(l)
i=0
while i!=5:
    print(l[i])
    i=i+1
