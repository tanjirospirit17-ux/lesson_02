import math


def square(side):
    area = side ** 2
    # Если аргумент не является целым числом, округляем результат вверх
    if not isinstance(side, int):
        return math.ceil(area)
    return area


# Примеры проверки
print(square(5))    # 25
print(square(5.1))  # 27 (5.1 ** 2 = 26.01, округляем вверх до 27)