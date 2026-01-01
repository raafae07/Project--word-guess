import random

word_list = ['python', 'java', 'kotlin', 'javascript', 'ruby', 'swift', 'go', 'rust', 'typescript', 'scala', 'haskell', 'elixir', 'clojure', 'perl', 'lua', 'dart', 'groovy', 'objectivec', 'matlab', 'fortran']
word = random.choice(word_list)

guessedWord = ['_'] * len(word)
attempts = 7
print("Welcome to the Word Guessing Game!")


