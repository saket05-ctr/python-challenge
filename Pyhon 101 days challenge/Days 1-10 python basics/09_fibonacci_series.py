def fibonacci_series(n):
    
    fibonacci = [0,1]

    for i in range(2,n):
        fibonacci.append(fibonacci[-1]+fibonacci[-2])
    return fibonacci

number = int(input("enter the number terms to print fibonacci:"))

result=fibonacci_series(number)

print(f"the fibnacci sreis for terms {number} is :",result)