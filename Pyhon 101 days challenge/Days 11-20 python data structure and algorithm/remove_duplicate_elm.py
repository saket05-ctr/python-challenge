def remove_duplicate(list):
    result=[]
    for item in list:
        if item not in result:
            result.append(item)  
    return result

list=[1,2,3,4,1,2,5,6,7,8,9]
for k in range(0,len(list)):
    print(list[k],end=" ")
input("press enter to remove all duplicates from the list: ")

list=remove_duplicate(list)

for k in range(0,len(list)):
    print(list[k],end=" ")