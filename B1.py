import re
import math
import calendar

Month = {name: i for i, name in enumerate(calendar.month_name)}


def split_sentences(text, separator):
    return re.split(separator, text.strip())


def open_file(name):
    answer = []
    with open(name, 'r', encoding='utf-8') as f:
        for line in f:
            answer.append(split_sentences(line, r"\s+"))
    return answer


def get_days_in_month(data):
    date = ' '.join(data[2])
    month_name, year = split_sentences(date, r",\s*")
    return calendar.monthrange(int(year), Month[month_name])[1] # возвращает кортеж из двух чисел: дня недели первого числа месяца и общего количества дней в этом месяце


def find_errors(data):
    errors = []
    seen = []
    days_in_month = get_days_in_month(data)

    for i in range(3, len(data)):
        if len(data[i]) < 2:
            continue
        day = int(data[i][0])
        line_number = i + 1
        if day < 1 or day > days_in_month:
            errors.append(("Invalid", day, line_number))
        elif day in seen:
            errors.append(("Repeated", day, line_number))
        else:
            seen.append(day)
    return errors


def get_precipitation(data, errors):
    error_lines = []
    for e in errors:
        error_lines.append(e[2])

    rain = {}                                     # день -> осадки
    for i in range(3, len(data)):
        if len(data[i]) < 2 or (i + 1) in error_lines:
            continue
        rain[int(data[i][0])] = float(data[i][1])
    return rain


def report(data, errors):
    name_project = ' '.join(data[0])
    location = ' '.join(data[1])
    date = ' '.join(data[2])
    days_in_month = get_days_in_month(data)
    rain = get_precipitation(data, errors)

    with open("My_Report.txt", "w", encoding="utf-8") as f:
        print("Programmer: Volkovskaya Margarita", file=f)
        print(name_project, file=f)
        print(file=f)
        print(f"Precipitation report for {location} during {date}", file=f)
        print(file=f)

        if errors:
            print(f"{'Error':<10}{'Day':>6}{'Line':>6}", file=f)
            for kind, day, line in errors:
                print(f"{kind:<10}{day:>6}{line:>6}", file=f)
            print(file=f)

        print("Day Amount Graph", file=f)
        for day in range(1, days_in_month + 1):
            if day in rain:
                stars = math.ceil(round(rain[day] / 0.25, 9))
                print(f"{day:>3}{rain[day]:>7.2f} {'*' * stars}".rstrip(), file=f)
            else:
                print(f"{day:>3}{'NA':>7}", file=f)
        print(file=f)

        print("Minimum  Maximum  Average", file=f)
        if rain:
            values = list(rain.values())
            average = sum(values) / days_in_month
            print(f"{min(values):>7.2f}{max(values):>9.2f}{average:>9.2f}", file=f)
        else:
            print(f"{'NA':>7}{'NA':>9}{'NA':>9}", file=f)


def main():
    input_data = open_file('Precip.txt')
    errors = find_errors(input_data)
    report(input_data, errors)

    print('Результат сохранен в файл My_Report.txt')


main()