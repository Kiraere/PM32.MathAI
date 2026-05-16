import numpy as np
import random
import json
import os
import matplotlib.pyplot as plt

# --- Етап 1: Генерація карти маршрутів з КООРДИНАТАМИ ---
def generate_map(n_cities=None):
    if n_cities is None:
        n_cities = random.randint(25, 35)
    
    coords = np.random.randint(0, 100, size=(n_cities, 2))
    dist_matrix = np.zeros((n_cities, n_cities))
    
    for i in range(n_cities):
        for j in range(i+1, n_cities):
            dist = np.linalg.norm(coords[i] - coords[j])
            dist_matrix[i][j] = dist_matrix[j][i] = dist
    
    map_data = {
        "n_cities": n_cities,
        "coords": coords.tolist(),
        "distances": dist_matrix.tolist()
    }
    
    with open("city_map.json", "w") as f:
        json.dump(map_data, f)
    
    print(f"Карту з {n_cities} містами згенеровано.")
    return n_cities, dist_matrix, coords

def load_map():
    if os.path.exists("city_map.json"):
        with open("city_map.json", "r") as f:
            data = json.load(f)
        return data["n_cities"], np.array(data["distances"]), np.array(data.get("coords", []))
    return None, None, None

# --- Етап 2: Мурашиний алгоритм ---
class AntColonySolver:
    def __init__(self, distances, n_ants, rho, alpha, beta):
        self.distances = distances
        self.n_cities = len(distances)
        self.n_ants = n_ants
        self.rho = rho     
        self.alpha = alpha 
        self.beta = beta   
        
        self.pheromone = np.ones((self.n_cities, self.n_cities))
        self.eta = 1.0 / (self.distances + 1e-10) 

    def run(self, iterations=100):
        best_path = None
        best_dist = float('inf')

        for _ in range(iterations):
            all_paths = []
            for _ in range(self.n_ants):
                path = self.find_path()
                dist = self.calc_dist(path)
                all_paths.append((path, dist))
                if dist < best_dist:
                    best_dist = dist
                    best_path = path
            
            self.pheromone *= (1 - self.rho) 
            for path, dist in all_paths:
                for i in range(self.n_cities - 1):
                    self.pheromone[path[i]][path[i+1]] += 1.0 / dist
                self.pheromone[path[-1]][path[0]] += 1.0 / dist
        
        return best_path, best_dist

    def find_path(self):
        path = [random.randint(0, self.n_cities - 1)]
        visited = set(path)
        
        while len(visited) < self.n_cities:
            curr = path[-1]
            probs = []
            for next_city in range(self.n_cities):
                if next_city not in visited:
                    p = (self.pheromone[curr][next_city] ** self.alpha) * \
                        (self.eta[curr][next_city] ** self.beta)
                    probs.append(p)
                else:
                    probs.append(0)
            
            probs = np.array(probs) / sum(probs)
            next_city = np.random.choice(range(self.n_cities), p=probs)
            path.append(next_city)
            visited.add(next_city)
        return path

    def calc_dist(self, path):
        d = 0
        for i in range(len(path) - 1):
            d += self.distances[path[i]][path[i+1]]
        d += self.distances[path[-1]][path[0]] 
        return d

# --- НОВА ВІЗУАЛІЗАЦІЯ (Зі стрілками та стартом) ---
def plot_best_path(coords, path, best_dist):
    plt.figure(figsize=(12, 9))
    
    # 1. Малюємо всі міста (сині крапки)
    plt.scatter(coords[:, 0], coords[:, 1], color='dodgerblue', s=80, edgecolor='black', zorder=3)
    
    # Підписуємо номери міст
    for i, (x, y) in enumerate(coords):
        plt.text(x + 1.5, y + 1.5, str(i), fontsize=10, fontweight='bold', color='midnightblue', zorder=4)

    # 2. Виділяємо точку СТАРТУ / ФІНІШУ
    start_city = path[0]
    plt.plot(coords[start_city, 0], coords[start_city, 1], marker='*', color='gold', 
             markersize=25, markeredgecolor='black', zorder=5)
    plt.text(coords[start_city, 0] - 5, coords[start_city, 1] + 4, 'СТАРТ / ФІНІШ', 
             fontsize=12, fontweight='bold', color='green', 
             bbox=dict(facecolor='white', alpha=0.7, edgecolor='green', boxstyle='round,pad=0.3'), zorder=6)

    # 3. Малюємо стрілки напрямку
    full_path = path + [path[0]] # Замикаємо коло
    
    for i in range(len(full_path) - 1):
        start_pos = coords[full_path[i]]
        end_pos = coords[full_path[i+1]]
        
        # Функція annotate ідеально підходить для малювання стрілок між двома точками
        plt.annotate("",
                     xy=end_pos,             # Куди вказує стрілка
                     xytext=start_pos,       # Звідки починається
                     arrowprops=dict(arrowstyle="->", color="crimson", lw=2, shrinkA=8, shrinkB=8),
                     zorder=2)
    
    # 4. Налаштування вікна
    plt.title(f"Найкращий маршрут (Мурашиний алгоритм)\nЗагальна довжина: {best_dist:.2f} | Міст: {len(coords)}", 
              fontsize=15, pad=15)
    plt.xlabel("Координата X")
    plt.ylabel("Координата Y")
    plt.grid(True, linestyle='--', alpha=0.6)
    
    # Відключаємо рамку зверху і справа для краси
    plt.gca().spines['top'].set_visible(False)
    plt.gca().spines['right'].set_visible(False)
    
    plt.tight_layout()
    plt.show()

# --- Головний запуск ---
if __name__ == "__main__":
    n, dists, coords = load_map()
    if n is None or len(coords) == 0:
        n, dists, coords = generate_map() 
    
    n_ants = 20
    rho = 0.5
    alpha = 1.0
    beta = 2.0
    
    print(f"\nЗапуск симуляцій...")
    
    # Запускаємо 1 велику симуляцію на 200 ітерацій для пошуку найкращого шляху
    solver = AntColonySolver(dists, n_ants, rho, alpha, beta)
    best_path, best_dist = solver.run(iterations=200)
    
    print(f"Готово! Найкращий знайдений шлях: {best_dist:.2f}")

    # Відкриваємо красивий графік
    plot_best_path(coords, best_path, best_dist)