# def even(num):
#     if num%2==0:
#         return True
#     else:
#         return False
l=[]
i=0
while i!=5:
    n=int(input("Enter numbers : "))
    l.insert(i,n) #or l.append(n)
    i=i+1
print(l)
# i=0
# while i!=5:
#     data=l[i]
#     choice=even(data)
#     if choice==True:
#         print(l[i])
#     i=i+1
#using filter() function
# res=list(filter(even,l))
#using lambda() function
res=list(filter(lambda n:n%2==0,l))
print(res)