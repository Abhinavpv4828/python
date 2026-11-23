class laptop:
    def __init__(self):
        self.brand="HP"
        self.color="white"
    def display(self):
        self.type="OLED"

l1=laptop()
print(l1.brand)
print(l1.color)
l1.display()
print(l1.type)
l1.cost=40000
print(l1.cost)