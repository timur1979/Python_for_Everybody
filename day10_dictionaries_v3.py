counts = {}

words = ["python", "machine", "python", "data", "machine"]

for word in words:
    counts[word] = counts.get(word, 0) + 1

print(counts)

