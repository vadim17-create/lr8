import openpyxl#Vadim,вариант 3
import matplotlib.pyplot as plt

# Открываем файл
wb = openpyxl.load_workbook('students.xlsx')
ws = wb.active

# Собираем все оценки
math_grades = []
physics_grades = []
info_grades = []

for row in ws.iter_rows(min_row=2, values_only=True):
    if row[0]:
        math_grades.append(row[1])
        physics_grades.append(row[2])
        info_grades.append(row[3])

# Количество оценок по предметам
total_math = len(math_grades)
total_physics = len(physics_grades)
total_info = len(info_grades)

# Диаграмма
subjects = ['Математика', 'Физика', 'Информатика']
totals = [total_math, total_physics, total_info]

plt.figure(figsize=(10, 6))
bars = plt.bar(subjects, totals, color=['blue', 'red', 'green'])

# Заголовок
plt.title('Общее количество оценок по предметам', fontsize=16)

# Легенда
plt.legend(['Все оценки'], loc='upper right')

plt.ylabel('Количество оценок')

plt.show()