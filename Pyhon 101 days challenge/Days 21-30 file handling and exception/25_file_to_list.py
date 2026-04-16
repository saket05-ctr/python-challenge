#Write a Python program to read a file line by line and store it into a list.


list=[] 
with open("25_file.txt","r") as f:
    for line in f:      #The 'for line in f' loop reads each line of the file once.
        data=line.strip()
        if data!="":  #Check for Non-Empty Lines..only non empty lines are added to list
            list.append(data)

print(list)
    