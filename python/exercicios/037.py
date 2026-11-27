'''aula 12
Escreva um programa que leia um  número inteiro qualquer e peça para o usuario escolher
qual sera a base de conversão:
1 para binario
2 para octal
3 para hexadecimal
'''

n = int(input('Insira um numero inteiro: '))

print('Escolha qual conversão você deseja: ')
print('1 - Binário\n2 - Octal\n3 - Hexadecimal')
escolha = int(input(('Escolha: ')))

if escolha == 1:
    print(bin(n))
elif escolha == 2:
    print(oct(n))
elif escolha == 3:
    print(hex(n))
else:
    print('\033[31mERRO! VOCÊ INSERIU UM NÚMERO INVALIDO!')