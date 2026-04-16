def linear_search(arr:list, n)-> int:
    for item in range(0, len(arr)):
        if arr[item]==n:
            return item
    return -1


list=[23,43,22,60,45,12,15,9,50]

num=int(input("enter a number to search in the list: "))

num_index = linear_search(list, num)
if num_index >= 0:
    print(f"The number found on index no. : {num_index}")
else:
    print("number not found!")