import matplotlib

import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

charts = Path("charts")
charts.mkdir(exist_ok=True)


def main():
    # Исходные данные
    days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
    visitors = [42, 55, 61, 58, 76, 33, 18]

    courses = ["Python", "Английский", "Дизайн", "Робототехника"]
    students = [34, 21, 17, 28]

    travel_minutes = np.array([
        8, 10, 12, 12, 14, 15, 15, 16, 17, 18,
        18, 19, 20, 20, 21, 22, 23, 24, 25, 26,
        28, 30, 32, 35, 37, 40, 42, 45, 48, 52,
    ])

    study_hours = [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6]
    test_score = [42, 47, 51, 56, 58, 64, 67, 71, 74, 81]

    # Задание 1. Посещения библиотеки
    fig, ax = plt.subplots()
    ax.plot(days, visitors, marker="o")
    ax.set_title("Посещения библиотеки за неделю")
    ax.set_xlabel("День недели")
    ax.set_ylabel("Посетители, чел.")
    ax.grid(True)
    fig.savefig(charts / "01_library.png", bbox_inches="tight")
    plt.close(fig)

    # Задание 2. Выбор факультативов
    fig, ax = plt.subplots()
    bars = ax.bar(courses, students)
    ax.bar_label(bars)
    ax.set_title("Запись на факультативы")
    ax.set_xlabel("Факультатив")
    ax.set_ylabel("Студенты, чел.")
    ax.set_ylim(0, 40)
    fig.savefig(charts / "02_courses.png", bbox_inches="tight")
    plt.close(fig)

