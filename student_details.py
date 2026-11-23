class student:
    def __init__(self,name,age,usn):
        self.sname=name
        self.sage=age
        self.susn=usn
    def detail(self):
        print("Name:",self.sname,", Age:",self.sage,", Usn:",self.susn)
s1=student("peter",22,46)
s2=student("krish",25,57)
s1.detail()
s2.detail()