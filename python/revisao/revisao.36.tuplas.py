'''Desafio 02 — Sistema de produtos
Você recebeu os seguintes dados:
produtos = (
    ("Notebook", 3500.00),
    ("Mouse", 80.00),
    ("Teclado", 150.00),
    ("Monitor", 900.00),
    ("Mouse", 80.00)
)
Seu objetivo:
1. Exibir o nome e o preço de cada produto utilizando for.
2. Contar quantas vezes o produto "Mouse" aparece.
3. Calcular o valor total de todos os produtos.
4. Encontrar o produto mais caro.
5. Fazer o desempacotamento dos dados de cada produto dentro do for.'''

produtos = (
    ("Notebook", 3500.00),
    ("Mouse", 80.00),
    ("Teclado", 150.00),
    ("Monitor", 900.00),
    ("Mouse", 80.00)
)

total = 0
mouse = 0
caro_valor = 0
caro_nome = "a"

for nome, preco in produtos:
    print(nome, preco)
    total += preco
    if nome == "Mouse":
        mouse += 1
    if preco > caro_valor:
        caro_valor = preco
        caro_nome = nome

print(f"Mouse aparece {mouse} vezes")
print(f"o valor total de todos os produtos é: R$ {total:.2f}")
print(f"O produto mais caro é o {caro_nome} custando R$ {caro_valor:.2f}")

    
