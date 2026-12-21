students = {
    "Toxir": {"phone": "991234567", "city": "Fergana"},
    "Sobir": {"phone": "901234567", "city": "Tashkent"},
    "Bakir": {"phone": "991234567", "city": "Fergana"},
    "Jalil": {"phone": "931234567", "city": "Andijan"}
}

shaharlar = set()
raqamlar = set()
for ism, s in students.items():
    print(ism, s["phone"], s["city"])
    shaharlar.add(s["city"])
    raqamlar.add(s["phone"])

print(shaharlar)
print(raqamlar)