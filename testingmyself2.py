students = [
    ["Harry", 37.21],
    ["Berry", 37.21],
    ["Tina", 37.2],
    ["Akriti", 41],
    ["Harsh", 39]
]

grades = sorted(set(student[1] for student in students))
second_lowest = grades[1]

names = sorted(
    student[0]
    for student in students
    if student[1] == second_lowest
)

for name in names:
    print(name)

print(second_lowest)