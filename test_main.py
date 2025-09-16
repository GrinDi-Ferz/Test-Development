import pytest

from main import check_month
from main import fio
from main import solve
#Тест № 1
def test_check_month_1():
        assert check_month(2) == 'Зима'

def test_check_month_2():
    assert check_month(6) == 'Лето'
    print(f'Второй месяц : {check_month(6)}')


@pytest.mark.parametrize(
    'a, expected',
    (
        (2, 'Зима'),
        (6, 'Лето'),
        (10, 'Осень'),
        (4, 'Весна')
    )
)
def test_check_month_with(a, expected):
    assert check_month(a) == expected

#Тест № 2
@pytest.mark.parametrize(
    'a, expected',
    [
        (['Иванов', 'Иван', 'Иванович'], 'ИИИ'),
        (['Жан', 'Клот', 'Вандамович'], 'ЖКВ'),
        (['Павлов', 'Иван', 'Уралович'], 'ПИУ'),
        (['Семейный', 'Доминик', 'Торретович'],'СДТ')

    ]
)
def test_check_fio_with(a, expected):
    assert fio(a) == expected

#Тест № 3
@pytest.mark.parametrize(
    'a, b, expected',
    [
        ([8, 5, 3, 2, 0, 1, 1], [3, 3, 3, 3, 3, 3, 3], 'черепаха'),
        ([8, 5, 3, 2, 2, 1, 1], [3, 3, 3, 3, 3, 3, 3], 'заяц'),
        ([8, 5, 3, 2, 1, 1, 1], [3, 3, 3, 3, 3, 3, 3], 'одинаково')
    ]
)

def test_check_solve_with(a, b, expected):
    assert solve(a, b) == expected