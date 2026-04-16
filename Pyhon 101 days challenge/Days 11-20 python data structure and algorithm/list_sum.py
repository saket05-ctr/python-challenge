def list_sum(l: list ,sum=0):
    if len(l)==1:
        return l[0]
    else:
        for elm in range(0,len(l)):
            sum=sum+l[elm]

    return sum

list=[]
print("You have to enter 10 numbers for a list")

for i in range (0,10):
    a=int(input("Enter a number: "))
    list.append(a)

sum=list_sum(list)
print(sum)
