import os
import numpy as np
import matplotlib.pyplot as plt
from load_data import load_spells_data

# --- Функции расчёта (пункты 1-6) ---

def calc_components_count(spell):
    # Пункт 6: вычисляемое значение (сколько всего компонентов требует заклинание: V + S + M)
    return spell['verbal'] + spell['somatic'] + spell['material']

def calc_average_range(data):
    # Пункт 2: средняя дистанция заклинаний (в футах)
    total_range = sum(s['range_feet'] for s in data)
    return total_range / len(data)

def get_top_school(data):
    # Пункт 3: школа магии с самым большим количеством заклинаний
    school_counts = {}
    for s in data:
        school = s['school']
        school_counts[school] = school_counts.get(school, 0) + 1
    top_school = max(school_counts, key=school_counts.get)
    return top_school, school_counts

def get_spells_by_level(data):
    # Пункт 4: количество заклинаний по уровням (от 0-го заговора до 9-го круга)
    level_counts = {}
    for s in data:
        lvl = s['level']
        level_counts[lvl] = level_counts.get(lvl, 0) + 1
    return dict(sorted(level_counts.items()))

def compare_schools(data, school1, school2):
    # Пункт 5: сравнение двух школ по количеству заклинаний и средней дистанции
    s1 = [s for s in data if s['school'] == school1]
    s2 = [s for s in data if s['school'] == school2]
    avg_r1 = sum(s['range_feet'] for s in s1) / len(s1) if s1 else 0
    avg_r2 = sum(s['range_feet'] for s in s2) / len(s2) if s2 else 0
    return (len(s1), avg_r1), (len(s2), avg_r2)

# --- Основной блок выполнения ---

def main():
    os.makedirs('results', exist_ok=True)
    os.makedirs('charts', exist_ok=True)

    data = load_spells_data('data/source.csv')
    total_rows = len(data)
    avg_range = calc_average_range(data)
    top_school, school_dict = get_top_school(data)
    level_dict = get_spells_by_level(data)

    # Сравниваем две популярные школы магии
    school_a, school_b = 'Evocation', 'Illusion'
    (cnt_a, rng_a), (cnt_b, rng_b) = compare_schools(data, school_a, school_b)

    # Среднее число компонентов (V + S + M) на одно заклинание
    avg_components = sum(calc_components_count(s) for s in data) / total_rows

    # Запись и вывод results/answers.txt
    report_lines = [
        f"Строк в файле: {total_rows}",
        f"Средняя дистанция заклинаний: {avg_range:.1f} футов",
        f"Самая многочисленная школа магии: {top_school} ({school_dict[top_school]} закл.)",
        f"Количество заклинаний по кругам (0-9): {level_dict}",
        f"Сравнение школ ({school_a} vs {school_b}): {cnt_a} закл. (ср. дистанция {rng_a:.1f} фт.) vs {cnt_b} закл. (ср. дистанция {rng_b:.1f} фт.)",
        f"Среднее количество компонентов (V+S+M) на заклинание: {avg_components:.2f}"
    ]

    output_text = "\n".join(report_lines)
    print(output_text)
    with open('results/answers.txt', 'w', encoding='utf-8') as f:
        f.write(output_text)

    # --- Блок NumPy ---
    # Берем дистанции заклинаний (ограничим выбросы в милях для наглядности или берем все)
    ranges = np.array([s['range_feet'] for s in data if s['range_feet'] <= 1000])
    print("\n--- NumPy Анализ ---")
    print("Форма массива дистанций (до 1000 фт.):", ranges.shape)
    print(f"Средняя дистанция: {ranges.mean():.2f}, Максимум: {ranges.max()}")
    above_avg = ranges[ranges > ranges.mean()]
    print("Заклинаний с дистанцией выше среднего:", len(above_avg))

    # Таблица из двух числовых столбцов: [круг заклинания, число компонентов (V+S+M)]
    table = np.array([[s['level'], calc_components_count(s)] for s in data])
    print("Форма таблицы (круг, кол-во компонентов):", table.shape)
    print("Первые 3 строки:\n", table[:3, :2])

    # --- Графики Matplotlib ---
    # 1. Линия: количество заклинаний по кругам (0-9)
    fig, ax = plt.subplots()
    ax.plot(list(level_dict.keys()), list(level_dict.values()), marker='o', color='darkblue')
    ax.set_title("Количество заклинаний по кругам (уровням)")
    ax.set_xlabel("Круг заклинания (0 = заговор)")
    ax.set_ylabel("Количество заклинаний")
    ax.set_xticks(range(0, 10))
    fig.savefig("charts/1_by_level.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    # 2. Столбцы: количество заклинаний по школам магии
    fig, ax = plt.subplots()
    ax.bar(list(school_dict.keys()), list(school_dict.values()), color='teal')
    ax.set_title("Распределение заклинаний по школам магии")
    ax.set_xlabel("Школа магии")
    ax.set_ylabel("Количество заклинаний")
    ax.set_ylim(bottom=0)
    plt.xticks(rotation=30, ha='right')
    fig.savefig("charts/2_by_school.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    # 3. Гистограмма: распределение дистанции заклинаний (до 500 футов)
    short_ranges = [s['range_feet'] for s in data if s['range_feet'] <= 500]
    fig, ax = plt.subplots()
    ax.hist(short_ranges, bins=15, edgecolor='black', color='coral')
    ax.set_title("Распределение дистанции заклинаний (до 500 футов)")
    ax.set_xlabel("Дистанция (футы)")
    ax.set_ylabel("Количество заклинаний")
    fig.savefig("charts/3_hist_range.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    # 4. Точки (Scatter): круг заклинания vs дистанция (до 500 футов)
    filtered_spells = [s for s in data if s['range_feet'] <= 500]
    levels_x = [s['level'] for s in filtered_spells]
    ranges_y = [s['range_feet'] for s in filtered_spells]
    fig, ax = plt.subplots()
    ax.scatter(levels_x, ranges_y, alpha=0.5, color='purple')
    ax.set_title("Зависимость дистанции от круга заклинания")
    ax.set_xlabel("Круг заклинания")
    ax.set_ylabel("Дистанция (футы)")
    ax.set_xticks(range(0, 10))
    ax.grid(True, linestyle='--', alpha=0.3)
    fig.savefig("charts/4_scatter_level_range.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

if __name__ == '__main__':
    main()