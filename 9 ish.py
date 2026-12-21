courses = {
    "Python": {"Toxir", "Sobir", "Bakir", "Jalil"},
    "Java": {"Sobir", "Jalil", "Anvar"},
    "Frontend": {"Toxir", "Bakir", "Anvar"}
}

p = courses["Python"]
j = courses["Java"]
f = courses["Frontend"]

print(p & j & f)
print(p & j)
print(p - j - f)
print(j & f)

for kurs, ism in courses.items():
    print(kurs, len(ism))