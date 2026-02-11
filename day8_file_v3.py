file = open("data.txt")

for line in file:
    line = line.strip()
    print(line)

file.close()
