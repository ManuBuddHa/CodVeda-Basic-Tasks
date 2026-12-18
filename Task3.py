filename = input("Enter File Name with extension : ")
try:
    with open(filename,'r') as file:
        count = 0
        for word in file.read():
            if word!="\n" and word!=" ":
                count+=1
        print("Number of Words = ",count)
except FileNotFoundError:
    print("File not Found")