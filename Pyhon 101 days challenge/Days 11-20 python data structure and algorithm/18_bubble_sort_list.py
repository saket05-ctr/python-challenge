# Python program to implement a bubble sort algorithm.

def bubble_sort(arr:list):
    for i in range(len(arr)-1,0,-1):
        for j in range(i):
            if (arr[j] > arr[j+1]):
                temp=arr[j]
                arr[j]=arr[j+1] #swaping can be done by arr[j],arr[j+1] = arr[j+1],arr[j]
                arr[j+1]=temp
    

list=[2,8,5,10,7]

print(f"list befor sorting: {list}")
bubble_sort(list)
print(f"list after sorting: {list}")

