'''07/09/2026 19;40
Quero que você faça uma função que receba 3 números e retorne o maior deles, sem usar max().

Exemplo:

resultado = maior_numero(10, 25, 7)
print(resultado)

Saída:

25

E dessa vez quero que você faça a função realmente resolver o problema — nada de input() dentro dela.'''

def maior_n(n1, n2, n3):
    maior = n1
    if n2 > maior:
        maior = n2
    if n3 > maior:
        maior = n3
    return maior

n1 = int(input('Insira um numero: '))
n2 = int(input('Insira um numero: '))
n3 = int(input('Insira um numero: '))

nmaior = maior_n(n1, n2, n3)
print(nmaior)

