import random
import tkinter as tk
from tkinter import ttk


game_states={
    "Random_number" : random.randint(1, 100),
    "numbers_of_tries" : 0,
    "win" : False,
}


def play():
    state = game_states
    if not state["win"]:
        try:
            player_choice=  int(number_input.get())
            state["numbers_of_tries"] +=1
            if player_choice == state["Random_number"]:
                label_final_result.config(text=f"Correct answer, the answer was {state['Random_number']}")
                label_result_tries.config(text=f"Numbers of tries was: {state['numbers_of_tries']}")
                state["win"] = True
            elif player_choice > state["Random_number"]:
                label_final_result.config(text="Try again, the right number is lower.")
            elif player_choice < state["Random_number"]:
                label_final_result.config(text="The correct number is higher.")
        except ValueError:
            label_final_result.config(text="Please, enter a valid number")

windown= tk.Tk()
windown.title("number guessing game")
windown.geometry("300x200")

label_explain_game=tk.Label(windown, text= "Choose the correct number bettwen  1 and 100")
label_explain_game.pack(pady=5)

number_input=tk.Entry(windown)
number_input.pack(pady=5)

button_play=tk.Button(windown, text="PLAY", command=play)
button_play.pack(pady=5)

label_final_result=tk.Label(windown, text="")
label_final_result.pack(pady=5)

label_result_tries=tk.Label(windown, text="")
label_result_tries.pack(pady=5)

windown.mainloop()