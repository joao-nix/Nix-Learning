'''16/09/2026 - 6.49 - 6.52
Próximo desafio — agora quero te apertar um pouquinho 😈

Usando a mesma matriz:

matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

Faça um programa que:

Percorra todos os números;
Conte quantos são pares;
Some todos os números pares;
No final mostre:
Quantidade de pares: 4
Soma dos pares: 20

Sem sum(), filter() ou list comprehension.'''

matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
qntd_pares = 0 
soma_pares = 0

for linhas in matriz:
    for numeros in linhas:
        if numeros %2 == 0:
            qntd_pares += 1
            soma_pares += numeros        
print(f"A quantidade de numeros pares encontradas foi: {qntd_pares}")
print(f"A soma de numeros pares encontradas foi: {soma_pares}")
