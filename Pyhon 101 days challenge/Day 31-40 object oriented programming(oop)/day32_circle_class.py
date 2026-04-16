class Circle:
    def __init__(self, radius):
        print("object is created...")
        self.radius= radius 
    
    def area(self):
        return self.radius* self.radius* 3.14
    
    def circumference(self):
        return 2* 3.14* self.radius

radius=int(input("enter radius of the circle: "))

cir1=Circle(radius)
area=Circle.area(cir1)
circum=Circle.circumference(cir1)
print("area of the circle is: ",area)
print("circumference of the circle is: ",circum)



        