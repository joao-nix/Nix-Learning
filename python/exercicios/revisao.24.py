'''08/09/2026 23:52-00:09
Desafio

Faça uma função:

somar_lista(lista)

que receba uma lista de números e retorne a soma de todos eles.

Exemplo:

numeros = [10, 20, 5, 15]

resultado = somar_lista(numeros)

print(resultado)

Resultado:

50
Regras:
❌ Não pode usar sum()
✅ Use um loop dentro da função
✅ A função deve receber a lista como parâmetro
✅ Deve usar return
❌ Nada de input() dentro da função'''

def somar_lista(lista):
    soma = 0
    for numero in lista:
        soma += numero
    return soma


numeros = list()
for c in range(4):
    numeros.append(int(input("Insira um numero para a lista: ")))

print(somar_lista(numeros))