products = {"olma": 12000, "banan": 25000, "uzum": 18000, "anor": 22000, "nok": 15000}

print(set(products))
print(set(products.values()))

for nom, narx in products.items():
    print(nom, narx)

products["shaftoli"] = 20000
print(products)