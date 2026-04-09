import math

# --- Етап 2: Структура даних для поля гри ---
class TicTacToe:
    def __init__(self):
        self.board = [' ' for _ in range(9)] # Поле 3х3 (індекси від 0 до 8)
        self.current_winner = None # Зберігає переможця поточної гри

    def print_board(self):
        # Візуалізація поточного стану поля
        for row in [self.board[i*3:(i+1)*3] for i in range(3)]:
            print('| ' + ' | '.join(row) + ' |')

    @staticmethod
    def print_board_nums():
        # Допоміжна функція: показує номери клітинок для зручності гравця
        number_board = [[str(i) for i in range(j*3, (j+1)*3)] for j in range(3)]
        for row in number_board:
            print('| ' + ' | '.join(row) + ' |')

    def available_moves(self):
        # Повертає список вільних клітинок
        return [i for i, spot in enumerate(self.board) if spot == ' ']

    def make_move(self, square, letter):
        # Робить хід, якщо клітинка вільна
        if self.board[square] == ' ':
            self.board[square] = letter
            # Після ходу одразу перевіряємо, чи він не став переможним
            if self.winner(square, letter):
                self.current_winner = letter
            return True
        return False

    def winner(self, square, letter):
        # Перевірка рядка
        row_ind = square // 3
        row = self.board[row_ind*3 : (row_ind+1)*3]
        if all([s == letter for s in row]):
            return True
            
        # Перевірка стовпця
        col_ind = square % 3
        column = [self.board[col_ind+i*3] for i in range(3)]
        if all([s == letter for s in column]):
            return True
            
        # Перевірка діагоналей (можлива лише для парних індексів: 0, 2, 4, 6, 8)
        if square % 2 == 0:
            diagonal1 = [self.board[i] for i in [0, 4, 8]]
            if all([s == letter for s in diagonal1]):
                return True
            diagonal2 = [self.board[i] for i in [2, 4, 6]]
            if all([s == letter for s in diagonal2]):
                return True
                
        return False

# --- Етап 3 та 4: Алгоритм Мінімакс (Дерево рішень) ---
def minimax(state, player):
    max_player = 'O'  # Комп'ютер завжди грає за 'O'
    
    # Визначаємо, хто робив хід ПЕРЕД цим викликом функції
    other_player = 'O' if player == 'X' else 'X'

    # 1. Базовий випадок: перевіряємо, чи не виграв попередній гравець
    if state.current_winner == other_player:
        # Якщо виграв 'O' - даємо позитивний бал, якщо 'X' - негативний
        num_empty = len(state.available_moves())
        if other_player == max_player:
            return {'position': None, 'score': 1 * (num_empty + 1)}
        else:
            return {'position': None, 'score': -1 * (num_empty + 1)}
            
    # 2. Базовий випадок: нічия (немає вільних клітинок)
    elif not state.available_moves():
        return {'position': None, 'score': 0}

    # 3. Ініціалізація найкращого результату
    if player == max_player:
        best = {'position': None, 'score': -math.inf} # Комп'ютер шукає максимум
    else:
        best = {'position': None, 'score': math.inf}  # Людина "шукає" мінімум

    # 4. Проходимося по всіх можливих гілках (вільних клітинках)
    for possible_move in state.available_moves():
        # Робимо тестовий хід
        state.make_move(possible_move, player)
        
        # Рекурсивний виклик для наступного гравця
        sim_score = minimax(state, other_player)

        # Відміняємо тестовий хід (повертаємось назад по дереву)
        state.board[possible_move] = ' '
        state.current_winner = None
        sim_score['position'] = possible_move

        # Оновлюємо найкращий результат
        if player == max_player: # Якщо хід комп'ютера
            if sim_score['score'] > best['score']:
                best = sim_score
        else: # Якщо прораховуємо хід людини
            if sim_score['score'] < best['score']:
                best = sim_score
                
    return best

# --- Етап 6: Логіка гри ---
def play(game, x_player, o_player, print_game=True):
    if print_game:
        print("Ласкаво просимо до гри 'Хрестики-нулики'!")
        print("Ось номери клітинок на полі:")
        game.print_board_nums()
        print("-" * 30)

    letter = 'X' # Людина починає першою
    
    while game.available_moves():
        if letter == 'O':
            # Хід комп'ютера (дерево рішень)
            square = minimax(game, 'O')['position']
        else:
            # Хід людини (з перевіркою на правильність вводу)
            valid_square = False
            while not valid_square:
                try:
                    square = int(input(f'\nВаш хід ({letter}), виберіть клітинку (0-8): '))
                    if square in game.available_moves():
                        valid_square = True
                    else:
                        print('Ця клітинка вже зайнята або не існує. Спробуйте ще раз.')
                except ValueError:
                    print('Невірний ввід. Введіть число від 0 до 8.')

        # Робимо хід і малюємо поле
        if game.make_move(square, letter):
            if print_game:
                print(f'\nГравець {letter} робить хід у клітинку {square}')
                game.print_board()

            # Перевіряємо, чи є переможець
            if game.current_winner:
                if print_game:
                    print("-" * 30)
                    print(f'*** {letter} ВИГРАВ! ***')
                return letter
                
            # Змінюємо гравця
            letter = 'O' if letter == 'X' else 'X'

    if print_game:
        print("-" * 30)
        print('*** НІЧИЯ! ***')

# --- ЗАПУСК ---
if __name__ == '__main__':
    t = TicTacToe()
    play(t, 'X', 'O')