def is_even(n):
    return n % 2 == 0

numbers = [3, 4, 7, 10]
for num in numbers:
    print(num, "even?", is_even(num))
