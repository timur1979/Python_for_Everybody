count = 0

file = open("data.txt")
for line in file:
    count += 1

file.close()
print("Total lines:", count)
