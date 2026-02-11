file = open("data.txt")

for line in file:
    if "python" in line.lower():
        print(line.strip())

file.close()

