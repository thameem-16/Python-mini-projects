import random

ROCK='r'
PAPER='p'
SCISSORS='s'
emojis = {ROCK:'🪨',PAPER:'📃',SCISSORS:'✂️'}
choices=tuple(emojis.keys())


def get_user_input():
    while True:
      user_choice = input('Rock or Paper or Scissor? (r/p/s): ')
      if user_choice in choices:
        return user_choice
      else:
        print("Invalid choice")

def display_choice(user_choice, com_choice):
    print(f'you choose {emojis[user_choice]}')
    print(f'computer choose {emojis[com_choice]}')

def display_result(user_choice, com_choice):
     if user_choice==com_choice:
       print("TIE!")
     elif ((user_choice==ROCK and com_choice==SCISSORS) or 
      (user_choice==PAPER and com_choice==ROCK) or 
      (user_choice==SCISSORS and com_choice==PAPER)):
      print('YOU  WON!')
     else:
      print('YOU  LOSS!')
 
def play():    
  while True:
    user_choice=get_user_input()
    com_choice = random.choice(choices)
    display_choice(user_choice, com_choice)
    display_result(user_choice, com_choice)
  
    contin=input('Want to continue? (y/n): ').lower()
    if contin=='n':
      break
    
play()

 

