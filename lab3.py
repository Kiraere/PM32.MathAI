import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import AgglomerativeClustering
import time

# Етап 2: Генерація тестової послідовності (N >= 1000)
def generate_data(n=1000):
    # Точки на одиничному квадраті [0, 1] x [0, 1]
    return np.random.rand(n, 2)

# Етап 3: Допоміжна функція для обчислення міри віддалі (Евклід)
def euclidean_distance(p1, p2):
    return np.sqrt(np.sum((p1 - p2)**2))

# Етап 4: Реалізація алгоритму K-means (ручна реалізація)
def k_means(data, k=4, max_iters=100):
    # Випадкова ініціалізація центроїдів з наявних точок
    idx = np.random.choice(data.shape[0], k, replace=False)
    centroids = data[idx]
    
    for _ in range(max_iters):
        # Призначення точок до найближчого центроїда
        labels = np.array([np.argmin([euclidean_distance(p, c) for c in centroids]) for p in data])
        
        # Оновлення центроїдів (середнє значення точок кластера)
        new_centroids = np.array([data[labels == i].mean(axis=0) if len(data[labels == i]) > 0 
                                  else centroids[i] for i in range(k)])
        
        # Якщо центроїди не змінилися — вихід
        if np.allclose(centroids, new_centroids):
            break
        centroids = new_centroids
        
    return labels, centroids

# Етап 7: Функція для оцінки якості (середня віддаль точок до їх центрів)
def evaluate_quality(data, labels, k):
    total_dist = 0
    actual_k = 0
    for i in range(k):
        cluster_points = data[labels == i]
        if len(cluster_points) > 0:
            centroid = cluster_points.mean(axis=0)
            dist = np.mean([euclidean_distance(p, centroid) for p in cluster_points])
            total_dist += dist
            actual_k += 1
    return total_dist / actual_k if actual_k > 0 else 0

# Головна частина програми
if __name__ == "__main__":
    N = 10000
    K = 6
    data = generate_data(N)
    
    # --- МЕТОД 1: K-means ---
    start_time = time.time()
    km_labels, km_centroids = k_means(data, k=K)
    km_time = time.time() - start_time
    km_quality = evaluate_quality(data, km_labels, K)
    
    # --- МЕТОД 2: Ієрархічна кластеризація ---
    start_time = time.time()
    # Використовуємо AgglomerativeClustering (метод Ward мінімізує дисперсію всередині кластерів)
    hc = AgglomerativeClustering(n_clusters=K)
    hc_labels = hc.fit_predict(data)
    hc_time = time.time() - start_time
    
    # Розраховуємо центри для ієрархічного методу вручну (для візуалізації та оцінки)
    hc_centroids = np.array([data[hc_labels == i].mean(axis=0) for i in range(K)])
    hc_quality = evaluate_quality(data, hc_labels, K)
    
    # --- Етап 6: Візуалізація результатів ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
    
    # Графік K-means
    ax1.scatter(data[:, 0], data[:, 1], c=km_labels, cmap='viridis', s=15, alpha=0.7)
    ax1.scatter(km_centroids[:, 0], km_centroids[:, 1], c='red', marker='X', s=200, label='Центроїди')
    ax1.set_title(f"K-means\nЯкість: {km_quality:.4f}, Час: {km_time:.4f}s")
    ax1.legend()
    
    # Графік Ієрархічної кластеризації (з доданими центрами)
    ax2.scatter(data[:, 0], data[:, 1], c=hc_labels, cmap='plasma', s=15, alpha=0.7)
    ax2.scatter(hc_centroids[:, 0], hc_centroids[:, 1], c='red', marker='X', s=200, label='Центри')
    ax2.set_title(f"Ієрархічна кластеризація\nЯкість: {hc_quality:.4f}, Час: {hc_time:.4f}s")
    ax2.legend()
    
    plt.tight_layout()
    plt.show()
    
    # Вивід результатів порівняння в консоль
    print("\n" + "="*40)
    print(f"ПОРІВНЯННЯ МЕТОДІВ (N={N}, K={K})")
    print("-" * 40)
    print(f"K-means:      Якість = {km_quality:.4f} | Час = {km_time:.4f} сек")
    print(f"Ієрархічна:   Якість = {hc_quality:.4f} | Час = {hc_time:.4f} сек")
    print("="*40)
    print("Примітка: Чим менше значення якості, тим щільніші кластери.")