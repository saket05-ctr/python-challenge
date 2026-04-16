def divide_number(divisor,divident):
    try:
        result=divident/divisor
    except ZeroDivisionError:
        print("error: division by zero ot defined!")
        return None
    except Exception as e:
        print(f"error: exception occured{e}")
        return None
    else:
        return result
    finally:
        print("execution of the divid_ number is completed.")

divident=float(input("enter the divident: "))
divisor=float(input("enter the divisor: "))

result=divide_number(divisor,divident)

if result is not None:
    print(f"{divident} divided by {divisor} the result is :{result}")