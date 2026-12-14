from fitness import users
from collections import Counter

def analyze_user_activity(users):
    top_users = users[:3]
    print("ТОП-3 АКТИВНЫХ ПОЛЬЗОВАТЕЛЕЙ:")
    for index in range(3):
        user  = top_users[index]
        workouts = user['workouts']
        calories = sum(w['calories'] for w in workouts)
        time = sum(w['duration'] for w in workouts)
        print(f"{index + 1}. {user['name']} ({user['fitness_level']}):")
        print(f"   Тренировок: {len(workouts)}")
        print(f"   Калорий: {calories}")
        print(f"   Время: {time / 60:.1f} часов")
        print()

def analyze_workout_types(workouts):
    answer = []
    answer1 = []
    if not workouts:
        print("Нет данных о тренировках")
        return answer
    # print("РАСПРЕДЕЛЕНИЕ ПО ТИПАМ ТРЕНИРОВОК:")
    types = list()
    for workout in workouts:
        if not workout['type'] in types:
            types.append(workout['type'])
    total_workouts = len(workouts)

    for type in types:
        count = sum(1 if w['type'] == type else 0 for w in workouts)
        total_time = (sum(w['duration'] if w['type'] == type else 0 for w in workouts))
        average_time = total_time / count
        sum_calories = (sum(w['calories'] if w['type'] == type else 0 for w in workouts))
        average_calories = sum_calories / count
        percent = count / total_workouts * 100


        type = type[0].upper() + type[1:]

        answer.append((type,percent))
        answer1.append((type,(sum_calories / total_time)))
        continue
        print('=' * 40)
        print(f"{type}: {count} тренировок ({percent:.1f}%)")
        print(f" Средняя длительность: {average_time:.0f} мин")
        print(f"Средние калории: {average_calories:.0f} ккал")
    print()
    answer1 = sorted(answer1, key=lambda w: w[1], reverse=True)
    return answer,answer1

def find_user_workouts(users,user_name):
    print(f"Все тренировки пользователя {user_name}:")
    for user in users:
        if user['name'] == user_name:
            return len(user['workouts'])
            if len(user['workouts']) == 0:
                print("Нет данных")
                return
            for workout in user['workouts']:
                print('=' * 40)
                print(f"workout_id: {workout['workout_id']}")
                print(f"date: {workout['date']}")
                print(f"type: {workout['type']}")
                print(f"duration: {workout['duration']}")
                print(f"distance: {workout['distance']}")
                print(f"calories: {workout['calories']}")
                print(f"avg_heart_rate: {workout['avg_heart_rate']}")
                print(f"intensity: {workout['intensity']}")
            print()
            break
    return 0


def analyze_user(user_name,users):
    pos = -1
    for index in range(len(users)):
        if users[index]['name'] == user_name:
            pos = index
            return sum([w['calories'] for w in users[pos]['workouts']])
    if pos == -1:
        print("Нет данных")
        return 0

    total_workouts = len(users[pos]['workouts'])
    total_calories = sum(w['calories'] for w in users[pos]['workouts'])
    total_time = sum(w['duration'] for w in users[pos]['workouts'])
    total_distance = sum(w['distance'] for w in users[pos]['workouts'])
    favourity = sorted(
    users[pos]['workouts'],
    key=lambda w: Counter(x['type'] for x in users[pos]['workouts'])[w['type']],
    reverse=True
    )[:1]


    print(f"ДЕТАЛЬНЫЙ АНАЛИЗ ДЛЯ ПОЛЬЗОВАТЕЛЯ: {user_name}")
    print('=' * 40)
    print(f"Возраст: {users[pos]['age']} лет, Вес: {users[pos]['weight']} кг")
    print(f"Уровень: {users[pos]['fitness_level']}")
    print(f"Тренировок: {total_workouts}")
    print(f"Сожжено калорий: {total_calories}")
    print(f"Общее время: {total_time / 60:.1f} часов")
    print(f"Пройдено дистанции: {total_distance:.1f} км")
    print(f"Средние калории за тренировку: {(total_calories / total_workouts):.0f}")
    print(f"Любимый тип тренировки: {favourity[0]['type']}")



workouts = [w for user in users for w in user['workouts']]
types,calories_efficiency = analyze_workout_types(workouts)



def main():
    analyze_user_activity(users)
    analyze_workout_types(workouts)
    user_name = input('input')
    find_user_workouts(users, user_name)
    analyze_user(user_name, users)


if __name__ == '__main__':
    main()