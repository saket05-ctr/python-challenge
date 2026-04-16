with open("21_file.txt", "r") as f:

    count=0
    line=f.readline()

    while(line!=""):
        count+=1
        line=f.readline()
print(count)
