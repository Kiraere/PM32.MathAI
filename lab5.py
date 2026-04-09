import random
import json
import os
import datetime

# --- ПАРАМЕТРИ ЗГІДНО З ЗАВДАННЯМ ---
DAYS = 5
MAX_LESSONS_PER_DAY = 5
TOTAL_SLOTS = DAYS * MAX_LESSONS_PER_DAY # 25 слотів на тиждень
CLASSES = ["3-A", "3-B"]
# 6-8 різних уроків
SUBJECTS = ["Математика", "Читання", "Я досліджую світ", "Англійська", "Музика", "Фізкультура", "Мистецтво"]
# Спеціалізовані приміщення (тільки одне на школу)
SPECIAL_ROOM_SUBJECTS = ["Фізкультура", "Музика"] 

class ScheduleSolver:
    def __init__(self, population_size=60):
        self.pop_size = population_size
        
    # Етап 1: Структура хромосоми (Розклад для всіх класів)
    def create_chromosome(self):
        chromosome = {}
        for cls in CLASSES:
            # Створюємо список уроків (23-25 занять на тиждень)
            lessons = [random.choice(SUBJECTS) for _ in range(TOTAL_SLOTS)]
            chromosome[cls] = lessons
        return chromosome

    # Етап 2: Цільова функція (Фітнес-функція) - оцінка якості
    def fitness(self, chromosome):
        penalty = 0
        for cls, lessons in chromosome.items():
            for day in range(DAYS):
                # Отримуємо уроки на конкретний день
                day_lessons = lessons[day*MAX_LESSONS_PER_DAY : (day+1)*MAX_LESSONS_PER_DAY]
                
                # Перевірка на "вікна" (Пункт 4 завдання)
                # Якщо після порожнього слоту (None) йде урок - це штраф
                has_gap = False
                for i in range(len(day_lessons) - 1):
                    if day_lessons[i] is None and day_lessons[i+1] is not None:
                        penalty += 20 

        # Перевірка накладок у спеціалізованих приміщеннях (Пункт 4 завдання)
        for i in range(TOTAL_SLOTS):
            special_count = 0
            for cls in CLASSES:
                if chromosome[cls][i] in SPECIAL_ROOM_SUBJECTS:
                    special_count += 1
            # Якщо два класи одночасно хочуть умовний спортзал - штраф
            if special_count > 1:
                penalty += 50 
        
        return 1 / (1 + penalty)

    # Етап 4: Мутація (Випадкова зміна одного уроку)
    def mutate(self, chromosome):
        cls = random.choice(CLASSES)
        idx = random.randint(0, TOTAL_SLOTS - 1)
        chromosome[cls][idx] = random.choice(SUBJECTS)
        return chromosome

    # Етап 5: Схрещування (Кросовер)
    def crossover(self, parent1, parent2):
        child = {}
        # Обираємо випадкову точку розриву
        split = random.randint(1, TOTAL_SLOTS - 1)
        for cls in CLASSES:
            child[cls] = parent1[cls][:split] + parent2[cls][split:]
        return child

    # Етап 6: Безпосередня реалізація алгоритму
    def solve(self, generations=150):
        # Етап 3: Ініціалізація популяції
        population = [self.create_chromosome() for _ in range(self.pop_size)]
        
        for gen in range(generations):
            # Сортуємо за якістю (фітнесом)
            population = sorted(population, key=lambda x: self.fitness(x), reverse=True)
            
            if gen % 50 == 0:
                print(f"Покоління {gen}: Найкращий фітнес-бал = {self.fitness(population[0]):.5f}")
            
            # Елітизм: залишаємо топ-10 найкращих без змін
            new_gen = population[:10]
            
            while len(new_gen) < self.pop_size:
                # Відбір батьків (турнірна селекція)
                p1, p2 = random.sample(population[:30], 2)
                child = self.crossover(p1, p2)
                
                # Шанс мутації 15%
                if random.random() < 0.15:
                    child = self.mutate(child)
                new_gen.append(child)
                
            population = new_gen
        
        return population[0]

# --- ГОЛОВНИЙ ЗАПУСК ТА РОБОТА З ФАЙЛОМ ---
if __name__ == "__main__":
    solver = ScheduleSolver()
    print("Запуск генетичного алгоритму... зачекайте.")
    best_schedule = solver.solve()
    
    file_path = "schedule.json"
    all_results = []

    # Перевіряємо та зчитуємо існуючі дані
    if os.path.exists(file_path) and os.path.getsize(file_path) > 0:
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                all_results = json.load(f)
                if not isinstance(all_results, list):
                    all_results = [all_results]
        except json.JSONDecodeError:
            all_results = []

    # Формуємо новий запис з датою та показником якості
    new_entry = {
        "date_time": str(datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")),
        "quality_score": round(solver.fitness(best_schedule), 6),
        "data": best_schedule
    }
    all_results.append(new_entry)

    # Записуємо оновлений список у файл
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(all_results, f, indent=4, ensure_ascii=False)

    print("-" * 40)
    print(f"Успішно! Новий розклад додано до '{file_path}'.")
    print(f"Загальна кількість збережених варіантів у файлі: {len(all_results)}")
    print("-" * 40)