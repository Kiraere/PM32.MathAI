import numpy as np
import matplotlib.pyplot as plt
import random

# Етап 6: Підінтегральні функції
def test_function(x):
    # Тестова функція: sin(x)
    return np.cos(x) 

def main_function(x):
    # Основна функція: e^(x^2)
    return np.exp(x**2)

# Етап 4: Аналітичне значення для тестової функції
def get_exact_test():
    # Інтеграл sin(x) від 0 до pi/2 дорівнює 1.0
    return 1.0

# Етап 7: Алгоритм Монте-Карло з візуалізацією
def monte_carlo_integration(func, a, b, n_points, mode_name):
    # Визначаємо межі прямокутника
    x_range = np.linspace(a, b, 1000)
    y_range = func(x_range)
    max_y = max(y_range)
    min_y = 0
    
    under_points_x = []
    under_points_y = []
    above_points_x = []
    above_points_y = []
    
    count_under = 0
    
    # Етап 5: Генерація випадкових точок (x, y)
    for _ in range(n_points):
        px = random.uniform(a, b)
        py = random.uniform(min_y, max_y)
        
        if py <= func(px):
            count_under += 1
            under_points_x.append(px)
            under_points_y.append(py)
        else:
            above_points_x.append(px)
            above_points_y.append(py)
            
    # Формула Монте-Карло: Площа прямокутника * (Точки_під / Всього_точок)
    rectangle_area = (b - a) * (max_y - min_y)
    estimated_integral = rectangle_area * (count_under / n_points)
    
    # Візуалізація результату
    plt.figure(figsize=(10, 6))
    plt.plot(x_range, y_range, color='black', linewidth=2, label='f(x)')
    plt.scatter(under_points_x, under_points_y, color='green', s=1, alpha=0.5, label='Точки під графіком')
    plt.scatter(above_points_x, above_points_y, color='red', s=1, alpha=0.3, label='Точки над графіком')
    
    plt.title(f"Метод Монте-Карло для {mode_name}\nІнтеграл ≈ {estimated_integral:.5f}")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.show()
    
    return estimated_integral

# Етап 8: Розрахунок похибок
def calculate_errors(exact, estimated):
    abs_error = abs(exact - estimated)
    rel_error = (abs_error / exact) * 100
    return abs_error, rel_error

# Головний блок
if __name__ == "__main__":
    N = 10000  # Кількість випадкових точок
    
    # --- ТЕСТОВА ЗАДАЧА ---
    # Інтегруємо sin(x) на проміжку [0, pi/2]
    a_test, b_test = 0, np.pi/2
    
    print(f"--- ТЕСТОВА ЗАДАЧА (f(x) = sin(x) на [0, pi/2]) ---")
    exact_test = get_exact_test()
    est_test = monte_carlo_integration(test_function, a_test, b_test, N, "sin(x)")
    
    abs_e, rel_e = calculate_errors(exact_test, est_test)
    
    print(f"Точне значення: {exact_test:.5f}")
    print(f"Оцінка Монте-Карло: {est_test:.5f}")
    print(f"Абсолютна похибка: {abs_e:.5f}")
    print(f"Відносна похибка: {rel_e:.2f}%")
    
    # --- ОСНОВНА ЗАДАЧА ---
    # Інтегруємо e^(x^2) на проміжку [1, 2]
    print("\n--- ОСНОВНА ЗАДАЧА (f(x) = e^(x^2) на [1, 2]) ---")
    est_main = monte_carlo_integration(main_function, 1, 2, N, "e^(x^2)")
    print(f"Оцінка Монте-Карло: {est_main:.5f}")
    print("Примітка: для цієї функції точне аналітичне значення відсутнє.")