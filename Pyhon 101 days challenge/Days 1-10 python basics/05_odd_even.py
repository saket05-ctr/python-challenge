def odd_even_check(num):
    if num<=0:
        print("enter another number!!")
    elif num%2 == 0:
        return 1
    else:
        return 0

num=int(input("enter a number to check ODD or EVEN: "))

odd_even_var= odd_even_check(num)
if odd_even_var == 1:
    print(f"{num} is an EVEN number!!")
elif odd_even_var==0:
    print(f"{num} is an ODD number!!")
    

