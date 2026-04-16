#Write a Python program to append a string to a file.

string=input("Enter string to append in the file: ") #taking the data from the user.

with open("24_file.txt","a") as f: 
    #appending the string. 
    f.write(string)
    
with open("24_file.txt","r") as f:
    #printing the data inside the file.
    print(f.read())



