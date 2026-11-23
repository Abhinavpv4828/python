a=str(input("Enter a name: "))
b=""
for i in str.lower(a):
    if i not in b:
        b=b+i
print(b)