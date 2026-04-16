class fiveDivisonError(Exception):
    # this exception class is called when five divison is occured 
    def __init__(self): #constructor to print message.
        print("cannot divide by 5")
    pass

try:
    n1=int(input("enteer first number: "))
    n2=int(input("enteer second number: "))
    if n2==5:
        raise fiveDivisonError # raising the error class if user want to divide by 5.
    result=n1/n2
    print("divison is : ",result)

except(fiveDivisonError,ZeroDivisionError) as e:
    print(e)

print("program is done.")