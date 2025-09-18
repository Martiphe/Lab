import math

a = input("Folder: ")
with open(f'{a}/step7_centered_mem_average.area', 'r') as file:
        lines = file.readlines()

# Извлекаем данные из первого столбца (MembArea или thickness), пропуская заголовок
column_data = []
for line in lines[1:]:  # Пропускаем первую строку (заголовок)
    columns = line.strip().split()
    try:
        value = float(columns[1])  # Берем только первый столбец
        column_data.append(value)
    except (ValueError, IndexError):
        continue  # Пропускаем строки с ошибками

# Вычисляем среднее (учитываем ВСЕ элементы)
apl_average = sum(column_data) / len(column_data)

# Вычисляем стандартное отклонение (std_dev)
sum_squared_errors = sum((x - apl_average) ** 2 for x in column_data)
std_dev = math.sqrt(sum_squared_errors / len(column_data))

# Стандартная ошибка среднего (SEM)
sem = std_dev / math.sqrt(len(column_data))

print(f'APL_{a}= {apl_average:.4f} ± {std_dev:.4f}')  # Форматируем вывод
