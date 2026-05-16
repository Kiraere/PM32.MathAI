import tkinter as tk
from tkinter import messagebox
import random  


class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Хрестики-нулики — дерево рішень")
        self.root.geometry("420x520")
        self.root.resizable(False, False)

        self.player = "X"
        self.computer = "O"
        self.current_turn = self.player
        self.board = [" " for _ in range(9)]
        self.buttons = []

        self.title_label = tk.Label(
            root,
            text="Гра «Хрестики-нулики»",
            font=("Arial", 20, "bold"),
            pady=15
        )
        self.title_label.pack()

        self.info_label = tk.Label(
            root,
            text="Ваш хід (X)",
            font=("Arial", 14),
            pady=10
        )
        self.info_label.pack()

        self.board_frame = tk.Frame(root)
        self.board_frame.pack(pady=10)

        self.create_board()

        self.restart_button = tk.Button(
            root,
            text="Почати заново",
            font=("Arial", 14, "bold"),
            width=16,
            command=self.reset_game,
            bg="#d9ead3"
        )
        self.restart_button.pack(pady=20)

    def create_board(self):
        """
        Створює 9 кнопок для ігрового поля 3x3.
        """
        for i in range(9):
            button = tk.Button(
                self.board_frame,
                text=" ",
                font=("Arial", 28, "bold"),
                width=5,
                height=2,
                command=lambda index=i: self.player_move(index)
            )
            button.grid(row=i // 3, column=i % 3, padx=5, pady=5)
            self.buttons.append(button)

    def player_move(self, index):
        """
        Обробляє хід користувача.
        """
        if self.board[index] != " ":
            return

        if self.current_turn != self.player:
            return

        self.make_move(index, self.player)

        if self.check_winner(self.board, self.player):
            self.info_label.config(text="Ви перемогли!")
            messagebox.showinfo("Результат", "Ви перемогли!")
            self.disable_board()
            return

        if self.is_draw(self.board):
            self.info_label.config(text="Нічия!")
            messagebox.showinfo("Результат", "Нічия!")
            self.disable_board()
            return

        self.current_turn = self.computer
        self.info_label.config(text="Хід комп’ютера...")
        self.root.after(400, self.computer_move)

    def computer_move(self):
        """
        Обирає найкращий хід для комп'ютера або робить помилку.
        """
        # Знаходимо всі вільні клітинки
        empty_spots = [i for i in range(9) if self.board[i] == " "]
        
        if not empty_spots:
            return

        # ДОДАНО: 30% шанс зробити випадковий (тупий) хід
        if random.random() < 0.10:
            print("Комп'ютер помилився і робить випадковий хід!") # Можете побачити це в терміналі
            best_move = random.choice(empty_spots)
        else:
            # 70% шанс зіграти ідеально через Minimax
            best_score = -float("inf")
            best_move = None

            for i in empty_spots:
                self.board[i] = self.computer
                score = self.minimax(self.board, 0, False)
                self.board[i] = " "

                if score > best_score:
                    best_score = score
                    best_move = i

        if best_move is not None:
            self.make_move(best_move, self.computer)

        if self.check_winner(self.board, self.computer):
            self.info_label.config(text="Комп’ютер переміг!")
            messagebox.showinfo("Результат", "Комп’ютер переміг!")
            self.disable_board()
            return

        if self.is_draw(self.board):
            self.info_label.config(text="Нічия!")
            messagebox.showinfo("Результат", "Нічия!")
            self.disable_board()
            return

        self.current_turn = self.player
        self.info_label.config(text="Ваш хід (X)")

    def minimax(self, board, depth, is_maximizing):
        """
        Алгоритм minimax.
        """
        if self.check_winner(board, self.computer):
            return 10 - depth

        if self.check_winner(board, self.player):
            return depth - 10

        if self.is_draw(board):
            return 0
            
        if is_maximizing:
            best_score = -float("inf")

            for i in range(9):
                if board[i] == " ":
                    board[i] = self.computer
                    score = self.minimax(board, depth + 1, False)
                    board[i] = " "
                    best_score = max(best_score, score)

            return best_score
        else:
            best_score = float("inf")

            for i in range(9):
                if board[i] == " ":
                    board[i] = self.player
                    score = self.minimax(board, depth + 1, True)
                    board[i] = " "
                    best_score = min(best_score, score)

            return best_score

    def make_move(self, index, symbol):
        """
        Виконує хід і оновлює кнопку на полі.
        """
        self.board[index] = symbol
        self.buttons[index].config(text=symbol, fg="blue" if symbol == "X" else "red") # Трохи додав кольору для краси

    def check_winner(self, board, symbol):
        """
        Перевіряє, чи є виграшна комбінація.
        """
        win_positions = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8), # Рядки
            (0, 3, 6), (1, 4, 7), (2, 5, 8), # Стовпці
            (0, 4, 8), (2, 4, 6)             # Діагоналі
        ]

        for a, b, c in win_positions:
            if board[a] == board[b] == board[c] == symbol:
                return True

        return False

    def is_draw(self, board):
        """
        Перевіряє, чи заповнене поле без переможця.
        """
        return " " not in board

    def disable_board(self):
        """
        Блокує всі кнопки після завершення гри.
        """
        for button in self.buttons:
            button.config(state="disabled")

    def reset_game(self):
        """
        Очищає поле та запускає нову гру.
        """
        self.board = [" " for _ in range(9)]
        self.current_turn = self.player
        self.info_label.config(text="Ваш хід (X)")

        for button in self.buttons:
            button.config(text=" ", state="normal")

if __name__ == "__main__":
    root = tk.Tk()
    game = TicTacToe(root)
    root.mainloop()