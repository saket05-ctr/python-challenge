def swap(a,b):
    a=a+b
    b=a-b
    a=a-b

    return(a,b)

num1=int(input("enter first number: "))
num2=int(input("enter second number: "))

print(f"Before swaping: num1={num1} and num2={num2}")

num1, num2=swap(num1,num2)

print(f"After swaping: num1={num1} and num2={num2}")
