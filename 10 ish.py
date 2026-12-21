students = {
    "Toxir": {"age": 17, "grades": [5, 4, 5, 3], "hobbies": ["coding", "football", "reading"]},
    "Sobir": {"age": 18, "grades": [4, 5, 4, 5], "hobbies": ["football", "swimming"]},
    "Bakir": {"age": 17, "grades": [3, 4, 5, 4], "hobbies": ["coding", "swimming", "reading"]}
}

mashgulotlar = set()
yoshlar = set()
for ism, s in students.items():
    print(ism, s["age"], sum(s["grades"]), len(s["hobbies"]))
    mashgulotlar.update(s["hobbies"])
    yoshlar.add(s["age"])

print(mashgulotlar)
print(set(students["Toxir"]["hobbies"]) & set(students["Bakir"]["hobbies"]))
print(yoshlar)