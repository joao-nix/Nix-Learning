'''08/09/2026 23:33
Crie uma função:

def potencia(numero, expoente=2):

Ela deve retornar o número elevado ao expoente.

Então:

print(potencia(5))

deve dar:

25

E:

print(potencia(5, 3))

deve dar:

125'''

def potencia(numero, expoente=2):
    return numero**expoente

numero = int(input('insira um numero: '))
expoente = int(input('insira o expoente: '))

print(potencia(numero, expoente))
