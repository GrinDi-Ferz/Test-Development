from typing import List
#Задание № 1
def check_month(month: int):
    if month == 12 or month <= 2 :
        result = "Зима"
        return result
    elif month >= 3 and month <= 5:
        result = "Весна"
        return result
    elif month >= 6 and month <= 8:
        result = "Лето"
        return result
    elif month >= 9 and month <= 11:
        result = "Осень"
        return result
    else:
        result = "Некорректный номер месяца"
        return result

# Задание № 2
def fio(initials: List[str]) -> str:
    # Напишите ваш код здесь
    famili = initials[0][0]
    name = initials[1][0]
    otchestvo = initials[2][0]
    result = famili + name + otchestvo
    return result

# Задание № 3
def solve(hare_distances: list, turtle_distances: list):
    hare_all = 0  # подсчитайте общую дистанцию зайца
    for hare in hare_distances:
        hare_all += hare

    turtle_all = 0  # подсчитайте общую дистанцию черепахи
    for turtle in turtle_distances:
        turtle_all += turtle

    # определите, кто из двоих прошел бОльшую дистанцию
    if hare_all > turtle_all:
        result = "заяц"
    elif hare_all < turtle_all:
        result = "черепаха"
    else:
        result = "одинаково"
    return result

