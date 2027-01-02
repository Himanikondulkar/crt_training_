class Doom:
    height = 290 
    weight = 77.5
    color = "green"


    def display(self):
        print("bhai ki height :",self.height)
        print("bhai ka weight :",self.weight)
        print("bhai ka color :",self.color)


d1 = Doom()
d2 = Doom()

#print(d1.color)
#print(d2.color)

d2.color = "red"
d2.height = 300
d2.weight = 80.0

#print(d2.color)

d1.display()
d2.display()

