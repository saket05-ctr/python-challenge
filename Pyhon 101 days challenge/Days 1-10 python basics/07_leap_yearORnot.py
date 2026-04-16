def check_leap_year(year):
    if year % 4 == 0:
        print(f"{year} is a leap year")
    else:
        print(f"{year} is not a leap year")
        
    
y=int(input("Enter a year: "))

check_leap_year(y)




