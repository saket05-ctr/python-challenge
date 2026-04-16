def binary_search(arr: list, n)->int:
    arr.sort()
    left,right = 0,len(arr)-1
    while(left<=right):
        mid =(left+right) // 2
        if(n == arr[mid]):
            return mid
        elif(n < arr[mid]):
            right=mid-1
        elif(n > arr[mid]):
            left=mid+1
    return -1
list=[2,10,12,7,9,15]

num=int(input("Enter a number for binary search in a list: "))
num_index=binary_search(list, num)

if num_index ==-1:
    print("Number not found!")
else:
    print(f"The number found at index number {num_index}")
