class TV:
    def __init__(self):
        self.brand="LG"
        self.cost=80000
    def display(self):
        print("Display is broken")
        print(self)
t1=TV()
print(t1.brand)
print(t1.cost)
t1.display()
print(t1)