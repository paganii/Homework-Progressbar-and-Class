from tkinter import *

class Species():
    a1 = 'mammals'
    a2 = 'reptiles'
    
    def display(self, a):
        print(a, "is a "+self.a2)
    def display2(self, a):
        print(a, "is a "+self.a1)
        
        
whale = Species()
whale.a2 = "fish"
print(whale.a2)
whale.display("whale")

cat=Species()
print(cat.a2)
cat.display2("cat")
