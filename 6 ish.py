students = {
    "Toxir": {"Python", "C++", "English"},
    "Sobir": {"Python", "Java"},
    "Bakir": {"C++", "English", "Python"},
    "Jalil": {"Java", "English"}
}

barchasi = set()
for ism, fanlar in students.items():
    print(ism, len(fanlar))
    barchasi.update(fanlar)

print(barchasi)
print(students["Toxir"] & students["Bakir"])
print(students["Sobir"] - students["Toxir"] - students["Bakir"] - students["Jalil"])