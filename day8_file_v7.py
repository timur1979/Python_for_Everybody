filename = input("Enter file name: ")

try:
    file = open(filename)
except:
    print("File not found")
    quit()

for line in file:
    print(line.strip())

file.close()
