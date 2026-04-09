import random
import math

def get_energy(board):
    n = len(board)
    conflicts = 0
    for i in range(n):
        for j in range(i + 1, n):
            if board[i] == board[j] or abs(i - j) == abs(board[i] - board[j]):
                conflicts += 1
    return conflicts

def print_board(board):
    n = len(board)
    print(f"\nГрафічне представлення дошки {n}x{n}:")
    for row in range(n):
        line = f"{n - row:<2} "
        for col in range(n):
            line += " Q " if board[col] == row else " . "
        print(line)
    print("   " + "  ".join([chr(97 + i) for i in range(n)]))

def simulated_annealing(n):
    # Початкова ініціалізація
    current_state = list(range(n))
    random.shuffle(current_state)
    
    initial_energy = get_energy(current_state)
    current_energy = initial_energy
    
    temp = 100.0          # Початкова температура
    alpha = 0.95          # Коефіцієнт охолодження
    min_temp = 0.01       # Поріг зупинки
    steps_per_temp = 50   # МІНІМАЛЬНА КІЛЬКІСТЬ КРОКІВ НА ОДНУ ТЕМПЕРАТУРУ
    
    iteration = 0
    
    while temp > min_temp and current_energy > 0:
        # Внутрішній цикл для стабілізації при певній температурі
        for _ in range(steps_per_temp):
            if current_energy == 0:
                break
                
            next_state = list(current_state)
            col = random.randint(0, n - 1)
            next_state[col] = random.randint(0, n - 1)
            
            next_energy = get_energy(next_state)
            delta_e = next_energy - current_energy
            
            if delta_e < 0:
                current_state = next_state
                current_energy = next_energy
            else:
                p = math.exp(-delta_e / temp)
                if random.random() < p:
                    current_state = next_state
                    current_energy = next_energy
            
            iteration += 1
        
        # Охолодження після виконання серії кроків
        temp *= alpha
        
    return current_state, initial_energy, current_energy, iteration

if __name__ == "__main__":
    try:
        n_input = int(input("Введіть розмір дошки N: "))
        if n_input < 4 and n_input != 1:
            print("Для N < 4 (крім 1) ідеального розв'язку не існує.")
        else:
            solution, start_e, end_e, total_steps = simulated_annealing(n_input)
            
            print("-" * 30)
            print(f"Початкова кількість конфліктів: {start_e}")
            print(f"Кінцева кількість конфліктів: {end_e}")
            print(f"Всього виконано спроб (кроків): {total_steps}")
            print("-" * 30)
            
            # Перевірка: якщо кінцева енергія > 0, рішення не знайдено
            if end_e == 0:
                print("Успіх! Ідеальне рішення знайдено.")
                print_board(solution)
            else:
                print("Рішення не знайдено (спробуйте збільшити температуру або N).")
                
    except ValueError:
        print("Помилка: введіть ціле число.")