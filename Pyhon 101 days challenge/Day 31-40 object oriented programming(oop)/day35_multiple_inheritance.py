#  Write a Python program to implement multiple inheritance.

class area:
    def sqArea(self):
        return self.length*self.length
    
    def recArea(self):
        return self.length * self.bredth
    
class perimeter:
    def sqPeri(self):
        return 4* self.length 
    
    def rectPeri(self):
        return 2*self.length + 2*self.bredth

class calculator(area,perimeter):

    def __init__(self,length,bredth):
        self.length=length
        self.bredth=bredth

    def show(self):
        Sq_Ar=self.sqArea()
        sq_perimetre=self.sqPeri()
        rec_area=self.recArea()
        rect_peri=self.rectPeri()

        print(f"Square Area: {Sq_Ar}")
        print(f"Rectangle Area: {rec_area}")
        print(f"Square Perimeter: {sq_perimetre}")
        print(f"Rectangle Perimeter: {rect_peri}")

    
obj1=calculator(10,2)
obj1.show()