def second_largest(list):
    list.sort()
    snd_largest_num=list[-2]
    return snd_largest_num

list=[]
print("Enter 10 numbers for a list: ")
for i in range(0, 10):
    a=int(input("Enter a number: "))
    list.append(a)

print(second_largest(list))
