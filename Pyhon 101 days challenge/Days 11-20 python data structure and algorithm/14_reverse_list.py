list=[1,2,3,4,1,2,5,6,7,8,9]
print(f"Before reversing the list: {list}")
list.reverse() #Using reverse() method 
print(f"after reversing the list: {list}")
#reversing a list using reversed() method 
print(f"reversing the list using reversed() method:\n") 
for item in reversed(list):
    print(f"{item}",end=" ")
