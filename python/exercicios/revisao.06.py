'''01/09/26
1. Contador
Peça 10 números ao usuário e, no final, mostre:
Quantos são pares
Quantos são ímpares'''
pares = 0
impares = 0
for c in range(10):
    numero = int(input("insira um numero: "))
    if numero % 2 == 0:
        pares = pares + 1
    else:
        impares = impares + 1
print(f'Dentre os 10 numeros digitados, {pares} são pares e {impares} sao impares.')
