students = {
    "Toxir": ["coding", "reading", "swimming"],
    "Sobir": ["boxing", "reading"],
    "Bakir": ["swimming", "writing"],
    "Jalil": ["coding", "football"]
}

barcha_mashgulotlar = set()

for mashgulotlar in students.values():
    barcha_mashgulotlar.update(mashgulotlar)

print(barcha_mashgulotlar)