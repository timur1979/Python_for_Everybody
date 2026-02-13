counts = {}

words = ["python", "machine", "python", "data", "machine"]

for word in words:
    if word not in counts:
        counts[word] = 1
    else:
        counts[word] += 1

print(counts)
