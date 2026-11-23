str=input("Enter a string : ")
rev=""
for i in str:
    rev=i+rev
if str==rev:
    print("it palindrome")
else:
    print("it is not palindrome")
