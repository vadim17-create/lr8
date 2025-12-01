import openpyxl#Vadim,вариант 3
import matplotlib.pyplot as plt

# Открываем файл
wb = openpyxl.load_workbook('students.xlsx')
ws = wb.active

# Собираем все оценки для каждого предмета
math_grades = []
physics_grades = []
info_grades = []

for row in ws.iter_rows(min_row=2, values_only=True):
    if row[0]:
        math_grades.append(row[1])
        physics_grades.append(row[2])
        info_grades.append(row[3])

# Считаем сколько всего оценок по каждому предмету
total_math = len(math_grades)
total_physics = len(physics_grades)
total_info = len(info_grades)

# Данные для диаграммы
subjects = ['Математика', 'Физика', 'Информатика']
totals = [total_math, total_physics, total_info]

# Диаграмма
plt.figure(figsize=(10, 6))
plt.bar(subjects, totals)

# Добавляем значения
for i, total in enumerate(totals):
    plt.text(i, total + 0.5, f'{total}', ha='center', fontweight='bold')


plt.show()