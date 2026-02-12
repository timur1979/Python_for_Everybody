numbers = [10, 20, 30, 40]
largest = None
for num in numbers:
    if largest is None or num > largest:
        largest = num

print("Largest:", largest)