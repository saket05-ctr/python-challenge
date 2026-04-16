def list_intersection_using_loop(arr1: list, arr2: list):
    for i in range(0,len(arr1)-1):
        for j in range(0,len(arr2)-1):
            if arr1[i]==arr2[j]:
                if arr1[i] not in list3: # To avoid adding duplicates in tle list3
                    list3.append(arr1[i])

def list_intersection_using_set(arr1: list, arr2:list):
    set1=set(arr1)
    set2=set(arr2)
    return list[(set1 & set2)]


list1 = [2, 8, 5, 10, 7]
list2 = [1, 2, 4, 8, 10, 9]
list3=[] 
list_intersection_using_loop(list1,list2)
print(f"using loop:\t{list3}")

list4=[]
list4=list_intersection_using_set(list1,list2)
print(f"using set:\t{list4}")




