import random

choices = ['Stone' , 'Paper' , 'Scissor']

def game():
    while True:
        comp_choice = random.choice(choices)
        user_choice = input("\nPlease enter your choice among among Stone or Paper or Scissor or if you don't wanna play then Stop: ")


        win_cond = {'STONE':'SCISSOR' , 'SCISSOR':'PAPER' , 'PAPER':'STONE'}
        if user_choice.upper() == 'STOP':
            break
        elif user_choice.upper()==comp_choice.upper():
            print(f"It's a draw, computer choice was also {comp_choice}")
        elif win_cond[user_choice.upper()]==comp_choice.upper():
            print(f"you won , computer choice was {comp_choice}")
        else:
            print(f'you lost , computer choice was {comp_choice}')

game()
        
    



