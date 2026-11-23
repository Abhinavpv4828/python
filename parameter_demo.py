class demo:
    def disp(self,a=10,b=20,c=30): #default argument
        print(a)
        print(b)
        print(c)
d1=demo()
x=11
y=22
z=33
d1.disp()
#actual parameter
d1.disp(x)
#actual parameter
d1.disp(x,y)
#actual parameter
d1.disp(z)
#actual parameter
d1.disp(y,z,x)
#formal parameter
d1.disp(c=z)
#formal parameter
d1.disp(a=z,b=x,c=y)