def analyze_text(text):
    words = text.split()
    print("Number of words in text:", len(words))
    
    
    letter = input("Please enter a letter to count: ")
    count = 0
    for char in text:
        if char == letter:
            count += 1

    print(f"Letter '{letter}' appears {count} times")



text = input("Enter a sentence: ")

print(text.lower())

analyze_text(text)
