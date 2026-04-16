#Write a Python program to implement a class with private attributes and methods.

class myclass:
    def __init__(self,value):
        self.public_attribute=value #public attribute 
        self.__private_attribute=value*2 #private attribute

    def public_method(self):
        #accessing the private method from inside the class
        print("this ia public method")

        self.__private_method()

    def __private_method(self): 
        print("this is a private method ")
        print(f"private attribute value is: {self.__private_attribute}")

    def get_private_attribute(self):
        return self.__private_attribute
    
    def set_private_attribute(self,value):
        self.__private_attribute = value

obj=myclass(10)
obj.public_method()

print(obj.public_attribute)
obj.public_method()

try:
    print(obj.__private_attribute)
except AttributeError as e:
    print(e)

try:
    obj.__private_method()
except AttributeError as e:
    print(e)

obj.set_private_attribute(100)
print(obj.get_private_attribute())




