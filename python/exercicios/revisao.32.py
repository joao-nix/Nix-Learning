'''16/09/2026 - 6.42 - 6.47
🎯 Desafio: faça um programa que percorra essa matriz e imprima somente os números pares, sem usar sum(), filter() ou list comprehension.
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
'''
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for linhas in matriz:
    for numeros in linhas:
        if numeros %2 == 0:
            print(f"um numero par foi encontrado: {numeros}")

