import matplotlib.pyplot as plt
import numpy as np

from features import types
from fitness import users


def workout_types(types):

    y = np.array([item[1] for item in types])
    names = [item[0] for item in types]

    plt.figure(figsize=(10, 10))
    plt.pie(y, labels=names, startangle=90, autopct='%1.1f%%')
    plt.title("Распределение типов тренировок")
    plt.show()


def activity(users):

    y = np.array(len(user['workouts']) for user in users)
    names = [user['name'] for user in users)]

    plt.figure(figsize=(10, 10))
    plt.pie(y, labels=names, startangle=90, autopct='%1.1f%%')
    plt.title("Активность пользователей(по количеству тренировок)")
    plt.show()



def main():
    workout_types(types)
    activity(users)



if __name__ == '__main__':
    main()
