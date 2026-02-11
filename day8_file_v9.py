filename = input("Enter file name: ")

try:
    with open(filename) as file:
        total_lines = 0
        total_words = 0

        for line in file:
            total_lines += 1
            total_words += len(line.split())

        print("Lines:", total_lines)
        print("Words:", total_words)

except:
    print("Error opening file")
