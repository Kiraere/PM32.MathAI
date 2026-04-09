import numpy as np
import random
import json
import os

# Етап 1: Генерація карти маршрутів
def generate_map(n_cities=None):
    if n_cities is None:
        n_cities = random.randint(25, 35) # Кількість міст N від 25 до 35
    
    # Створюємо матрицю відстаней від 10 до 100
    dist_matrix = np.random.randint(10, 101, size=(n_cities, n_cities))
    np.fill_diagonal(dist_matrix, 0) # Відстань до самого себе = 0
    
    # Робимо матрицю симетричною (дорога туди = дорозі назад)
    dist_matrix = (dist_matrix + dist_matrix.T) // 2
    
    map_data = {
        "n_cities": n_cities,
        "distances": dist_matrix.tolist()
    }
    
    # Запис у файл для повторного використання
    with open("city_map.json", "w") as f:
        json.dump(map_data, f)
    
    print(f"Карту з {n_cities} містами згенеровано та збережено.")
    return n_cities, dist_matrix

def load_map():
    if os.path.exists("city_map.json"):
        with open("city_map.json", "r") as f:
            data = json.load(f)
        return data["n_cities"], np.array(data["distances"])
    return None

# Етап 2: Мурашиний алгоритм
class AntColonySolver:
    def __init__(self, distances, n_ants, rho, alpha, beta):
        self.distances = distances
        self.n_cities = len(distances)
        self.n_ants = n_ants
        self.rho = rho     # Константа випаровування
        self.alpha = alpha # Вага феромону
        self.beta = beta   # Вага видимості (1/відстань)
        
        # Початковий рівень феромонів (одиниці)
        self.pheromone = np.ones((self.n_cities, self.n_cities))
        self.eta = 1.0 / (self.distances + 1e-10) # Видимість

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
            
            # Оновлення феромонів
            self.pheromone *= (1 - self.rho) # Випаровування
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
        d += self.distances[path[-1]][path[0]] # Повернення додому
        return d

# Етап 3: Аналіз результатів (10 симуляцій)
if __name__ == "__main__":
    n, dists = generate_map() # Або load_map()
    
    # Параметри для аналізу (можна змінювати згідно з пунктом 3 завдання)
    n_ants = 20
    rho = 0.5
    alpha = 1.0
    beta = 2.0
    
    print(f"\nЗапуск 10 симуляцій для аналізу...")
    results = []
    for i in range(10):
        solver = AntColonySolver(dists, n_ants, rho, alpha, beta)
        path, dist = solver.run(iterations=50)
        results.append(dist)
        print(f"Симуляція {i+1}: Найкоротший шлях = {dist}")

    print(f"\nСередній результат: {np.mean(results)}")
    print(f"Найкращий результат: {min(results)}")

