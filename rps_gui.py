import tkinter as tk
import random

choices = ["rock", "paper", "scissors"]
user_score = 0
computer_score = 0

def play(user_choice):
    global user_score, computer_score

    computer_choice = random.choice(choices)

    result_text.set(f"You: {user_choice} | Computer: {computer_choice}")

    if user_choice == computer_choice:
        outcome.set("It's a Tie!")
    elif (user_choice == "rock" and computer_choice == "scissors") or \
         (user_choice == "scissors" and computer_choice == "paper") or \
         (user_choice == "paper" and computer_choice == "rock"):
        outcome.set("You Win! 🎉")
        user_score += 1
    else:
        outcome.set("Computer Wins! 🤖")
        computer_score += 1

    score.set(f"Score → You: {user_score} | Computer: {computer_score}")

# Window
root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("400x350")

tk.Label(root, text="Rock Paper Scissors Game", font=("Arial", 16, "bold")).pack(pady=10)

# Buttons
frame = tk.Frame(root)
frame.pack(pady=10)

tk.Button(frame, text="Rock", width=10, command=lambda: play("rock")).grid(row=0, column=0, padx=5)
tk.Button(frame, text="Paper", width=10, command=lambda: play("paper")).grid(row=0, column=1, padx=5)
tk.Button(frame, text="Scissors", width=10, command=lambda: play("scissors")).grid(row=0, column=2, padx=5)

# Result display
result_text = tk.StringVar()
outcome = tk.StringVar()
score = tk.StringVar()

tk.Label(root, textvariable=result_text).pack(pady=10)
tk.Label(root, textvariable=outcome, font=("Arial", 12, "bold")).pack()
tk.Label(root, textvariable=score).pack(pady=5)

# Exit button
tk.Button(root, text="Exit", command=root.quit).pack(pady=10)

root.mainloop()