'''10/09/2026 6:06 - 6:15
🎯 Próximo desafio — um degrau acima

Agora quero uma função que faça duas coisas ao mesmo tempo:

def analisar_lista(lista):

Ela deve retornar duas informações:

Quantos números são pares
Quantos números são ímpares

Exemplo:

numeros = [1, 4, 7, 10, 13, 20]

pares, impares = analisar_lista(numeros)

print(pares)
print(impares)

Resultado:

3
3
Regras:
✅ Use for
✅ Use if
✅ Use return
❌ Não use len()
❌ Não use funções prontas para contar
❌ Não altere a lista

Dica: Python consegue retornar mais de um valor numa função. 👀
'''

def analisar_lista(lista):
    pares = []
    impares = []
    for numero in lista:
        if numero %2 == 0:
            pares.append(numero)
        else:
            impares.append(numero)
    return pares, impares

numeros = list()
for c in range(6):
    numeros.append(int(input("Insira um numero para a lista: ")))

pares, impares = analisar_lista(numeros)
print(f"pares = {pares}\n{len(pares)} numeros pares")
print(f"impares = {impares}\n{len(impares)} numeros impares")
