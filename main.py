class Regtangle:
    def __init__(self,l,w):
        self.l=l
        self.w= w  
    def area(self):
        return self.l*self.w
r1=Regtangle(10, 5)
print(r1.area())