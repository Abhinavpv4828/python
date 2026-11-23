class calci:
    def add(self, a,b):
        x=a+b
        y=a-b
        z=a*b
        if b!=0:
            w = a / b
        else:
            w=print("division is not possible")
        return x,y,z,w
c1=calci()
p=int(input("Enter a number: "))
q=int(input("Enter a number: "))
r1,r2,r3,r4=c1.add(p,q)
print(r1)
print(r2)
print(r3)
print(r4)