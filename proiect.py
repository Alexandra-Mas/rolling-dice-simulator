import tkinter as tk
import random

DICE_FACES = {
    1: "⚀",
    2: "⚁",
    3: "⚂",
    4: "⚃",
    5: "⚄",
    6: "⚅"
}

def roll_dice():
    d1 = random.randint(1, 6)
    d2 = random.randint(1, 6)

    dice1_label.config(text=DICE_FACES[d1])
    dice2_label.config(text=DICE_FACES[d2])
    total_label.config(text=f"Total: {d1 + d2}")

def reset():
    dice1_label.config(text="🎲")
    dice2_label.config(text="🎲")
    total_label.config(text="Total: -")

window = tk.Tk()
window.title("Dice Rolling Simulator")
window.geometry("420x320")
window.resizable(False, False)

title_label = tk.Label(
    window,
    text="Dice Rolling Simulator",
    font=("Arial", 18, "bold"),
    bg="yellow"

)
title_label.pack(pady=15)

dice_frame = tk.Frame(window)
dice_frame.pack(pady=25)

dice1_label = tk.Label(dice_frame, text="🎲", font=("Arial", 70))
dice1_label.pack(side="left", padx=25)

dice2_label = tk.Label(dice_frame, text="🎲", font=("Arial", 70))
dice2_label.pack(side="left", padx=25)

total_label = tk.Label(window, text="Total: -", font=("Arial", 15, "bold"))
total_label.pack(pady=10)

buttons_frame = tk.Frame(window)
buttons_frame.pack(pady=15)

roll_button = tk.Button(
    buttons_frame,
    text="Roll Dice",
    font=("Arial", 12),
    width=12,
    command=roll_dice
)
roll_button.pack(side="left", padx=10)

reset_button = tk.Button(
    buttons_frame,
    text="Reset",
    font=("Arial", 12),
    width=12,
    command=reset
)
reset_button.pack(side="left", padx=10)

window.mainloop()