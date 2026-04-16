def check_prime(num: int):
    for i in range(2,num):
        if(num % i == 0):
            return 1
            break
    return 0
            
n=int(input("enter a number: "))

result=check_prime(n)
if(result==1):
    print(f"{n} is not a prime number!!")
elif(result==0):
    print(f"{n} is a prime number!!")
    