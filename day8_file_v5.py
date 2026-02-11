file = open("data.txt")

word_count = 0
for line in file:
    words = line.split()
    word_count += len(words)

file.close()
print("Total words:", word_count)
