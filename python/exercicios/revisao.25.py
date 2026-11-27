'''09/09/2026 00:20 - 00:24
Desafio

Crie:

def filtrar_pares(lista):

Ela deve receber uma lista de números e retornar uma nova lista contendo somente os números pares.

Exemplo:

numeros = [1, 4, 7, 10, 13, 20]

resultado = filtrar_pares(numeros)

print(resultado)

Deve resultar em:

[4, 10, 20]
Regras:
❌ Não use filter()
❌ Não altere a lista original
✅ Use for
✅ Use if
✅ Crie uma nova lista dentro da função
✅ Use return
'''

def filtrar_pares(lista):
    pares = list()
    for numero in lista:
        if numero % 2 == 0:
            pares.append(numero)
    return pares

numeros = list()
for c in range(6):
    numeros.append(int(input("Insira um numero para a lista: ")))

print(filtrar_pares(numeros))
