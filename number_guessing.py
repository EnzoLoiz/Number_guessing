import random 


def jogar():
    print("Game of Guessing")
    Random_number = random.randint(1, 100)
    numbers_of_tries = 0
    win = False


while not win:
    player_choice=  int(input("Try to guess the number bettwen 1 and 100:  "))
    numbers_of_tries +=1
    if player_choice == Random_number:
        print(f"Correct answer, the answer was {Random_number}")
        print(f"Numbers of tries was: {numbers_of_tries}")
        win = True
    elif player_choice > Random_number:
        print("Try again, the right number is lower.")
    elif player_choice < Random_number:
        print("The correct number is higher.")

