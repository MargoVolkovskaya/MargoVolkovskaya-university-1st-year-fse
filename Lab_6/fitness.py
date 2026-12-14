import xml.etree.ElementTree as ET

def  load_users_data():
    try:
        user_tree = ET.parse('users.xml')
        users = []
        for user_elem in user_tree.getroot().findall('user'):
            user = {
                'user_id': int(user_elem.find('user_id').text),
                'name': user_elem.find('name').text,
                'age': int(user_elem.find('age').text),
                'weight': int(user_elem.find('weight').text),
                'fitness_level': user_elem.find('fitness_level').text,
                'workouts': []
            }
            users.append(user)
        return users
    except FileNotFoundError:
        print("Файл не найден")
        return []



def load_workouts_data(users):
    try:
        workouts_tree = ET.parse('workouts.xml')
        for workout_elem in workouts_tree.getroot().findall('workout'):
            user_id = int(workout_elem.find('user_id').text)

            if not(1 <= user_id <= len(users)):
                print(f"Неизвестный пользователь: {user_id}")
                continue

            users[user_id - 1]['workouts'].append ({
                'workout_id': int(workout_elem.find('workout_id').text),
                'date': workout_elem.find('date').text,
                'type': workout_elem.find('type').text,
                'duration': int(workout_elem.find('duration').text),
                'distance': float(workout_elem.find('distance').text),
                'calories': int(workout_elem.find('calories').text),
                'avg_heart_rate': float(workout_elem.find('avg_heart_rate').text),
                'intensity': workout_elem.find('intensity').text,
            })


    except FileNotFoundError:
        print("Файл не найден")



def get_stats(users):
    workouts = [w for user in users for w in user['workouts']]
    total_time = sum(w['duration'] for w in workouts)
    calories = sum(w['calories'] for w in workouts)
    total_distance = sum(w['distance'] for w in workouts)
    print("ОБЩАЯ СТАТИСТИКА")
    print('=' * 50)
    print('Всего тренировок: ',len(workouts))
    print('Всего пользователей: ',len(users))
    print('Сожжено калорий: ',calories)
    print(f'Общее время: {total_time / 60:.1f} часов')
    print(f'Пройдено дистанции: {total_distance:.1f} км')


users = load_users_data()
load_workouts_data(users)
users = sorted(users, key=lambda user: len(user['workouts']), reverse=True)

def main():
    get_stats(users)


if __name__ == '__main__':
    main()