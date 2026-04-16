class BMW:
    def __init__(self):
        print("Object of BMW class is created..\n")
        
    def fuel_type(self):
        print("fuel type of BMW is: disel")

    def max_speed(self):
        print("speed limit of the BMW is: 100kmh")
    
class Mercedes(BMW): #inheriting the class Mercedes from class BMW.
    def __init__(self):
        print("Object of Mercedes class is created..\n")

    def fuel_type(self):
        print("fuel type of Mercedesis: petrol") #overriding the function of BMW class 

    def max_speed(self):
        print("speed limit of the Mercedes is: 140kmh")#overriding the function of BMW class 

    
B1=BMW() #creating instance of class BMW
M1=Mercedes()#creating instance of class Mercedes

for obj in (B1,M1): #using for loop to implement polymorphism.
    obj.fuel_type()
    obj.max_speed()
