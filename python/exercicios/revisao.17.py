'''02/09/2026
3. 🔥 Misturando os dois

Faça um programa que peça números infinitamente.

Se digitar 0 → encerra
Se digitar um número negativo → ignora e continua
Se digitar um número positivo → imprime o número

Exemplo:

Digite: 10
10

Digite: -5

Digite: 20
20

Digite: 0

Programa encerrado.

Aqui você vai usar while + break + continue.'''


n =1
while True:
    n = int(input("Insira um numero: "))
    if n < 0:
        continue
    elif n == 0:
        break
    else:
        print(n)
print('Programa encerrado.')

    
