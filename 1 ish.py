students = {
    "Toxir": [5, 4, 3, 4, 4],
    "Sobir": [4, 5, 5, 4, 3],
    "Bakir": [3, 3, 4, 5, 5],
    "Jalil": [5, 5, 4, 5, 5]
}

natija = {}
for ism, baholar in students.items():
    natija[ism] = sum(baholar)

print(natija)  