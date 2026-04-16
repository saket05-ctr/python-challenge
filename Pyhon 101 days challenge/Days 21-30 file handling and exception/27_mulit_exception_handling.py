# Write a Python program to handle multiple exceptions.
 

def process_data(data,divisor):
    try:
        int_data=int(data)
        result=int_data/divisor
    except ValueError:
        print("erro: input string cannot be converted to an integer!!")
        return None
    except ZeroDivisionError:
        print("error: division by zero ot defined!")
        return None
    finally:
        print("execution of the function is completed.")
    return result

user_input=input("enter a number:")
divisor=int(input("enter a divisor to divede the number:"))

result=process_data(user_input,divisor)

if result is not None:
    print(f"On dividing {user_input} by {divisor} we get {result}")