entregas = {
    "quinta": {"ifood": 158.84, "dinheiro": 25.00},
    "sexta": {"ifood": 29.23, "99": 23.50},
    "sabado": {"ifood": 185.12, "99": 17.00},
}

total = 0
maior = 0
dia_maior = "a"
total_dia = 0 

for dia , valor in entregas.items():
    total_dia = sum(valor.values())
    print(f"{dia} = R$ {total_dia:.2f}")
    total += total_dia
    if total_dia > maior:
        maior = total_dia
        dia_maior = dia

print(f"O total da semana foi: R$ {total:.2f}")
print(f"O melhor dia foi {dia_maior} com R$ {maior:.2f}")
