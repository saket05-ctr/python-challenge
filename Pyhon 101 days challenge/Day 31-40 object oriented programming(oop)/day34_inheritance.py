class Rectangle: #class with methods to calculate area and perimeter

    def perimeter(self):
        peri = 2*self.length + 2*self.width
        return peri
    
    def area(self):
        area = self.length*self.width
        return area
    
class Costing(Rectangle):
    def __init__(self,length,width):
        print("instance for Class costing is created..")
        self.length=length
        self.width=width
        
    
    def fenecing_cost(self, rate):
        fcost = rate*self.perimeter() #inheriting the perimeter method from rectangle class
        return fcost
    
    def tiling_cost(self, rate): #inheriting the area method from rectangle class
        T_cost = rate*self.area()
        return T_cost

rect1= Costing(10,5) # creating instance for class Costing
print("cost of fencing the rectangle is: ",rect1.fenecing_cost(5))
print("cost of tiling the rectangle is: ",rect1.tiling_cost(10))

        

        