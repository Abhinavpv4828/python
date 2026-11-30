def fun1(): #first clss function
    print("inside fun1")
def fun2(ptr): # higher order function
    print("Entering fun2")
    ptr()
    print("leaving fun2")
fun1()
fun2(fun1)