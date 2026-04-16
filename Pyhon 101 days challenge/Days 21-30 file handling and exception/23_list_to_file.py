#Write a Python program to write a list to a file.

list=["ram","mohan","sohan","shyam"]

with open("23_file.txt","a") as f:
    for item in list:
        string=item
        f.write(string +"\n")

with open("23_file.txt","r") as f:
    data=f.read()
    print(data)



