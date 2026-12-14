import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Patch


from features import types
from features import calories_efficiency
from features import analyze_user
from fitness import users
from features import find_user_workouts

def workout_types(types):

    y = np.array([item[1] for item in types])
    names = [item[0] for item in types]

    plt.figure(figsize=(12, 7))
    plt.pie(y, labels=names, startangle=90, autopct='%1.1f%%')
    plt.title("Распределение типов тренировок")
    plt.show()


def activity():
    y = np.array([find_user_workouts(users, user['name']) for user in users])
    names = [user["name"] for user in users]

    plt.figure(figsize=(10, 5))
    bars = plt.bar(names, y, color="#B3DCF2", width=0.75)

    # Цифры над столбцами
    plt.bar_label(bars, padding=3, fontsize=9)

    # Оформление
    plt.title(
        "Активность пользователей (количество тренировок)",
        fontweight="bold",
        fontsize=12,
    )
    plt.xlabel("Пользователи")
    plt.ylabel("Количество тренировок")
    plt.xticks(rotation=45, ha="right")
    plt.ylim(0, max(y) + 0.6)

    plt.tight_layout()
    plt.show()


def efficiency():
    y = np.array([temp[1] for temp in calories_efficiency])
    names = [temp[0] for temp in calories_efficiency]

    plt.figure(figsize=(5, 5))
    bars = plt.bar(names, y, color="#800080", width=0.75)

    # Цифры над столбцами
    plt.bar_label(bars,fmt='%.2f', padding=3, fontsize=9)

    # Оформление
    plt.title(
        "Эффективности тренировок(калории/минуту)",
        fontweight="bold",
        fontsize=12,
    )
    plt.xlabel("Тип тренировки")
    plt.ylabel("Калории в минуту")
    plt.xticks(rotation=45, ha="right")
    plt.ylim(0, max(y) + 0.6)

    plt.tight_layout()
    plt.show()

def calories_comparison():
    list_calories = [(analyze_user(user['name'],users),user['name'],user['fitness_level']) for user in users]
    list_calories = sorted(list_calories,key=lambda w: w[0], reverse=True)

    y = np.array([temp[0] for temp in list_calories])
    names = [temp[1] for temp in list_calories]


    color_map = {
        'продвинутый': 'red',
        'средний': 'orange',
        'начальный': 'green',
    }


    plt.figure(figsize=(12, 7))
    colors = [color_map.get(temp[2].lower(), 'gray') for temp in list_calories]
    bars = plt.bar(names, y, color=colors, width=0.75)

    # Цифры над столбцами
    plt.bar_label(bars, padding=3, fontsize=9)

    legend_handles = [
        Patch(facecolor='red', label='Продвинутый'),
        Patch(facecolor='orange', label='Средний'),
        Patch(facecolor='green', label='Начальный'),
    ]
    plt.legend(handles=legend_handles)

    # Оформление
    plt.title(
        "Сравнение пользователей по общим затраченным калориям",
        fontweight="bold",
        fontsize=12,
    )
    plt.xlabel("Пользователи")
    plt.ylabel("Общие калории")
    plt.xticks(rotation=45, ha="right")
    plt.ylim(0, max(y) + 0.6)

    plt.tight_layout()
    plt.show()






def main():
    workout_types(types)
    activity()
    efficiency()
    calories_comparison()


if __name__ == '__main__':
    main()
