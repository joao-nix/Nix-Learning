'''02/09/2026 - 23:52
Exercício 3 — return

Crie uma função:

calcular_dobro(numero)

que retorne o dobro do número recebido.

Por exemplo:

resultado = calcular_dobro(8)
print(resultado)

deve resultar em:

16'''

def calcular_dobro(numero):
    return (numero * 2)

numero = int(input('Insira um numero: '))
result = calcular_dobro(numero)
print(result)
