import tkinter as tk
from tkinter import messagebox
import random

# Danh sách từ bí mật
WORDS = ["apple", "rebus", "table", "chair", "plant", "light", "mouse", "grape", "brick", "train"]

WORD_LEN = 5
MAX_TRIES = 6

class WordleGame:
    def __init__(self, master):
        self.master = master
        self.master.title("Wordle Unlimited - Python Edition")
        self.master.resizable(False, False)

        self.frame = tk.Frame(self.master, padx=10, pady=10, bg="#121213")
        self.frame.pack()

        self.play_area()

        self.entry = tk.Entry(self.master, font=("Consolas", 16), justify="center")
        self.entry.pack(pady=10)
        self.entry.focus()

        self.button = tk.Button(self.master, text="Enter", command=self.check_guess, font=("Consolas", 14))
        self.button.pack()

        self.play_again_button = tk.Button(self.master, text="Play Again", command=self.reset_game, font=("Consolas", 12))
        self.play_again_button.pack(pady=5)

        self.reset_game()

    def play_area(self):
        self.cells = [[None for _ in range(WORD_LEN)] for _ in range(MAX_TRIES)]
        for r in range(MAX_TRIES):
            for c in range(WORD_LEN):
                cell = tk.Label(
                    self.frame,
                    text="",
                    width=4,
                    height=2,
                    font=("Consolas", 18, "bold"),
                    bg="#3a3a3c",
                    fg="white",
                    relief="solid",
                    borderwidth=1
                )
                cell.grid(row=r, column=c, padx=4, pady=4)
                self.cells[r][c] = cell

    def check_guess(self):
        guess = self.entry.get().lower().strip()
        if len(guess) != WORD_LEN:
            messagebox.showwarning("Lỗi", f"Từ phải có {WORD_LEN} chữ cái!")
            return

        if self.current_row >= MAX_TRIES:
            messagebox.showinfo("Kết thúc trò chơi", f"Từ đúng là: {self.target.upper()}")
            return

        feedback_colors = ["#3a3a3c"] * WORD_LEN
        target_copy = list(self.target)

        # Bước 1: Đánh dấu các chữ đúng vị trí (🟩)
        for i in range(WORD_LEN):
            if guess[i] == target_copy[i]:
                feedback_colors[i] = "#538d4e"  # xanh lá
                target_copy[i] = None

        # Bước 2: Đánh dấu các chữ đúng sai vị trí (🟨)
        for i in range(WORD_LEN):
            if guess[i] in target_copy and feedback_colors[i] == "#3a3a3c":
                feedback_colors[i] = "#b59f3b"  # vàng
                target_copy[target_copy.index(guess[i])] = None

        # Hiển thị kết quả lên GUI
        for i in range(WORD_LEN):
            self.cells[self.current_row][i].config(text=guess[i].upper(), bg=feedback_colors[i])

        # Kiểm tra thắng
        if guess == self.target:
            messagebox.showinfo("Chúc mừng!", f"Bạn đã đoán đúng từ: {self.target.upper()} 🎉")
            self.current_row = MAX_TRIES  # khóa trò chơi
            return

        # Sang lượt kế tiếp
        self.current_row += 1
        self.entry.delete(0, tk.END)

        # Hết lượt
        if self.current_row == MAX_TRIES:
            messagebox.showinfo("Thua rồi 😢", f"Từ đúng là: {self.target.upper()}")

    def reset_game(self):
        self.target = random.choice(WORDS)
        self.current_row = 0
        self.entry.delete(0, tk.END)

        for r in range(MAX_TRIES):
            for c in range(WORD_LEN):
                self.cells[r][c].config(text="", bg="#3a3a3c")

if __name__ == "__main__":
    root = tk.Tk()
    game = WordleGame(root)
    root.mainloop()
