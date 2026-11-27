'''Leia um número inteiro N e mostre o fatorial dele.
Exemplo: fatorial de 5 = 5 x 4 x 3 x 2 x 1 = 120'''

n = int(input('Insira um número inteiro: '))
primeirofatorial = n
texto = (n '=') + (' = 'n'x')
resultado = 0
for c in range (0,n+1):
    primeirofatorial -= 1
    resultado = n * (primeirofatorial)
    texto = texto + (primeirofatorial'x')
print(f'{texto}={resultado}')

