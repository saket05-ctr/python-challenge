def find_largest(num1,num2,num3):
    if(num1>num2 and num1>num3):
        return num1
    elif(num2>num1 and num2>num3):
        return num2
    else:
        return num3

n1=int(input("Enter a number: "))
n2=int(input("Enter a number: "))
n3=int(input("Enter a number: "))

largest_num=find_largest(n1,n2,n3)

print(f"The largest number among the entered number is: {largest_num}")