'''01/09/26
2. Maior número
Peça 5 números ao usuário e descubra qual foi o maior número, usando for.
Não pode usar max().'''

maior = int(input('Insira um número: '))
for c in range(4):
    numero = int(input('Insira um número: '))
    if numero > maior:
        maior = numero

print(maior)