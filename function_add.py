#no_para_no_return
def add():
    a=10
    b=20
    c=a+b
    print(c)
add()

#with_para_no_return
def add(a,b):
    print(a+b)
add(10,20)

#no_para_with_return
def add():
    a=10
    b=20
    c=a+b
    return c
print(add())


#with_para_with_return
def add(a,b):
    return a+b
print(add(10,20))