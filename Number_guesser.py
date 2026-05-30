# Number Guesser Game by Ashfall

score = 0
secret_number = 7
guess = int(input('Enter your number: '))

while guess != secret_number:
    if guess > secret_number:
        print('Number too high, try again!')
    else:
        print('Number too low, try again!')
    guess = int(input('Enter your number: '))
    
score += 1
print(f'You guessed correctly! Score: {score}')

