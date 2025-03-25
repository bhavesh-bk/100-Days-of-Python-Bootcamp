import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''


rps = [rock, paper, scissors]
ch = int(input('Choose 0 for rock/1 for paper/2 for scissors'))
print(f'You chose \n {rps[ch]}')
r = random.randint(0,2)
print(f'Computer chose \n{rps[r]}')
if (ch == 0 and r == 1) or (ch == 1 and r == 2) or (ch == 2 and r == 0):
    print('Computer won')
elif ch == r:
    print('Its a draw')
else:
    print('You won')
