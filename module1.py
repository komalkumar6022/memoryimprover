import tkinter as tk
import random
import winsound

# 🔢 Game Settings
matrix_size = 5
max_rounds = 3
score_per_round = 333

# 🎮 Game State Manager
class GameState:
    matrix_data = []
    score = 0
    round_number = 1
    target_numbers = []

def show_matrix():
    GameState.matrix_data = [[random.randint(10, 99) for _ in range(matrix_size)] for _ in range(matrix_size)]
    target = random.choice([num for row in GameState.matrix_data for num in row])
    GameState.target_numbers.append(target)

    root = tk.Tk()
    root.title(f"🧠 Round {GameState.round_number}: Memorize the Matrix")
    root.configure(bg="#d0e8f2")

    timer_label = tk.Label(root, text="Time left: 5", font=("Arial", 14), fg="blue", bg="#d0e8f2")
    timer_label.grid(row=0, column=0, columnspan=matrix_size, pady=5)

    for i in range(matrix_size):
        for j in range(matrix_size):
            number = GameState.matrix_data[i][j]
            label = tk.Label(root, text=str(number), font=("Arial", 16), width=4,
                             borderwidth=1, relief="solid", bg="#f0f9ff")
            label.grid(row=i + 1, column=j, padx=3, pady=3)

    def countdown(time_left):
        if time_left > 0:
            timer_label.config(text=f"Time left: {time_left}")
            root.after(1000, countdown, time_left - 1)
        else:
            root.destroy()
            open_quiz_window()

    countdown(5)
    root.mainloop()

def open_quiz_window():
    quiz = tk.Tk()
    quiz.title(f"❓ Round {GameState.round_number}: Quiz Time")
    quiz.configure(bg="#fff9e6")

    target = GameState.target_numbers[-1]
    all_numbers = [num for row in GameState.matrix_data for num in row]

    question = tk.Label(quiz, text=f"Was {target} in the matrix?", font=("Arial", 16), bg="#fff9e6")
    question.pack(pady=20)

    result_label = tk.Label(quiz, font=("Arial", 14), bg="#fff9e6")
    result_label.pack(pady=10)

    def check_answer(user_says_yes):
        is_present = target in all_numbers
        if user_says_yes == is_present:
            winsound.PlaySound("correct.wav", winsound.SND_FILENAME)
            result_label.config(text="✅ Correct!", fg="green")
            GameState.score += score_per_round
        else:
            winsound.PlaySound("wrong.wav", winsound.SND_FILENAME)
            result_label.config(text="❌ Incorrect!", fg="red")

        next_btn = tk.Button(
            quiz,
            text="Next Round" if GameState.round_number < max_rounds else "Show Score",
            font=("Arial", 12), bg="#d1d1ff",
            command=lambda: next_round(quiz)
        )
        next_btn.pack(pady=10)

    tk.Button(quiz, text="Yes", width=12, font=("Arial", 12),
              bg="#d1ffd1", command=lambda: check_answer(True)).pack(pady=5)
    tk.Button(quiz, text="No", width=12, font=("Arial", 12),
              bg="#ffd1d1", command=lambda: check_answer(False)).pack(pady=5)

    quiz.mainloop()

def next_round(current_window):
    current_window.destroy()
    GameState.round_number += 1

    if GameState.round_number <= max_rounds:
        show_matrix()
    else:
        show_score()

def show_score():
    final = tk.Tk()
    final.title("🎯 Final Score")
    final.configure(bg="#f3e5f5")

    score_label = tk.Label(final, text=f"Your Score: {GameState.score}/999", font=("Arial", 18),
                           fg="purple", bg="#f3e5f5")
    score_label.pack(pady=30)

    msg = tk.Label(final, text="Thanks for playing!", font=("Arial", 14), bg="#f3e5f5")
    msg.pack(pady=10)

    final.mainloop()

# 🔁 Start Game
show_matrix()
