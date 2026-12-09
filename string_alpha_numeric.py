str=input("Enter a string:")
print(str)
if str.isalpha():
    print("only alphabet")
elif str.isdigit():
    print("only digits")
elif str.isalnum():
    print("both")
else:
    print("other character")