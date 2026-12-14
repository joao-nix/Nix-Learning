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

'''Bônus pra fechar conjuntos de verdade, tenta sozinho:

Adiciona "pastel" no conjunto da terça com .add() e remove "esfiha" com .discard()
Com o dicionário de entregas de ontem, descobre quais plataformas você usou na semana, sem repetir
'''

terca_set.add("pastel")
terca_set.discard("esfiha")

entregas = {
    "quinta": {"ifood": 158.84, "dinheiro": 25.00},
    "sexta": {"ifood": 29.23, "99": 23.50},
    "sabado": {"ifood": 185.12, "99": 17.00},
}

entregas_set = set()
for dia, valor in entregas.items():
    entregas_set.update(valor.keys())

print(entregas_set)
