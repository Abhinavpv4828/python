#!!!!!local_sope
# a=10
# def outer():
#     a=15
#     def inner():
#         a=20
#         print(a)
#     inner()
# outer()
#
#!!!!!enclosed_sope
# a=10
# def outer():
#     a=15
#     def inner():
#         #a=20
#         print(a)
#     inner()
# outer()
#
#!!!!!global_sope
# a=10
# def outer():
#     #a=15
#     def inner():
#         #a=20
#         print(a)
#     inner()
# outer()

#!!!!!built-in_sope
#a=10
def outer():
    #a=15
    def inner():
        #a=20
        print(a)
    inner()
outer()