import random

guess_number=random.randint(1,100)
while True:
    try:
      guess = int(input('Guess the number between 1 to 100: '))
      if guess>guess_number:
         print('Too High!')
      elif guess<guess_number:
         print('Too Low!')
      else:
         print('Congratulation! You guessed it')
         break
    except ValueError:
        print('Enter a valid number')
  