# 1. Print each character of a string
text = "Python"

for letter in text:
    print(letter)

# 2. Print a string backwards character by character
length = len(text)
print(length)

for letter in range(len(text) - 1, -1, -1):
    print(text[letter])