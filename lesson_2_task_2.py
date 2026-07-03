def is_year_leap(year):
    return year % 4 == 0


# Вызов функции и сохранение результата в переменную
year = 2024
result = is_year_leap(year)

# Вывод результата в требуемом формате
print(f"год {year}: {result}")