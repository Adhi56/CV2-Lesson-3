word = input("Choose a word \n")

vowels = ['a','e','i','o','u']
vowel = 0

for letter in word:
    if letter in vowels:
        print(letter)