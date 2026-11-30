def outer():
    print("inside outer")
    def inner():
        print("inside inner")
    inner()# correct way of calling nested function
outer()
# inner() it will through error