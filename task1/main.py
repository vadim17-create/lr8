import openpyxl#Vadim,вариант 3

# Открываем файл
wb = openpyxl.load_workbook('students.xlsx')
ws = wb.active

# Собираем данные
students = []
for row in ws.iter_rows(min_row=2, values_only=True):
    if row[0]:
        students.append((row[1], row[2], row[3]))

# Подсчет
math_above = sum(1 for s in students if s[0] > 5)
physics_above = sum(1 for s in students if s[1] > 5)
informatics_above = sum(1 for s in students if s[2] > 5)
total = len(students)

# Результаты
print("Задание 1: Количество учащихся с отметкой выше 5")
print(f"Математика: {math_above} из {total}")
print(f"Физика: {physics_above} из {total}")
print(f"Информатика: {informatics_above} из {total}")