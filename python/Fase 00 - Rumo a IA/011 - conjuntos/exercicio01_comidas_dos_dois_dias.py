'''Quais comidas apareceram nos dois dias, sem repetir
Quais apareceram só na terça'''

segunda = ["pizza", "lanche", "açaí", "pizza", "sushi"]
terca = ["lanche", "pizza", "esfiha"]

segunda_set = set(segunda)
terca_set = set(terca)

print("A comida que aparecem nos dois dias são:")
print(segunda_set & terca_set)

print("\nA comida que aparecem só na terça são:")
print(terca_set - segunda_set)
