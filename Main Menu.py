import os
import tkinter as tk
from tkinter import messagebox

GAME_PATHS = {
    "Snake Game": 'c:/Users/Akshi Chauhan/OneDrive/Desktop/sem 5/gamess cs/snake game 5.py',
    "Turtle Racing Game": 'c:/Users/Akshi Chauhan/OneDrive/Desktop/sem 5/gamess cs/turtle racing game.py',
    "Rainbow Collector Game": 'c:/Users/Akshi Chauhan/OneDrive/Desktop/sem 5/gamess cs/rainbow game 1.py',
    "Cricket Game": 'c:/Users/Akshi Chauhan/OneDrive/Desktop/sem 5/gamess cs/cricket game 2 (1).py',
    "Calculator": 'c:/Users/Akshi Chauhan/OneDrive/Desktop/sem 5/gamess cs/calculator game 4.py'
}

import subprocess

def launch_game(game_name):
    root.withdraw()  # Hide menu while game runs
    subprocess.call(['python', GAME_PATHS[game_name]])
    root.deiconify()  # Show menu again after game closes

def on_exit():
    if messagebox.askokcancel("Exit", "Do you want to exit?"):
        root.destroy()

root = tk.Tk()
root.title("Game Menu")
root.geometry("350x600")
root.configure(bg="#f7cac9")

tk.Label(root, text="Select a Game", font=("Arial", 25, "bold"), bg="#f7cac9").pack(pady=20)

for game in GAME_PATHS:
    tk.Button(
        root, text=game, font=("Arial", 14), width=25, height=2,
        command=lambda g=game: launch_game(g)
    ).pack(pady=8)

tk.Button(
    root, text="Exit", font=("Arial", 14), width=25, height=2, bg="#ff6961",
    command=on_exit
).pack(pady=20)

root.protocol("WM_DELETE_WINDOW", on_exit)
root.mainloop()