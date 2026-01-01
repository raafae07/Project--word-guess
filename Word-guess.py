import random

word_list = [
    'python', 'java', 'syntax', 'javascript', 'notation', 'algorithim', 'variable',
    'loop', 'typescript', 'function', 'computer', 'library', 'framework',
    'compiler', 'array', 'list', 'tree', 'cache', 'matlab', 'processor'
]

word = random.choice(word_list)
guessedWord = ['_'] * len(word)
attempts = 10

print("Welcome to the Computer Science Word Guessing Game!")

while attempts > 0:
    print('\nCurrent word: ' + ' '.join(guessedWord))
    guess = input('Guess a letter: ').lower()

    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                guessedWord[i] = guess
        print('Great guess!')
    else:
        attempts -= 1
        print('Wrong guess! Attempts left: ' + str(attempts))

    if '_' not in guessedWord:
        print('\nCongratulations! You guessed the word: ' + word)
        break

if attempts == 0 and '_' in guessedWord:
    print('\nYou\'ve run out of attempts! The word was: ' + word)
