'''aula 12
desenvolva uma lógica que leia o peso e a altura de uma pessoa, calcule seu IMC e mostre seu status, de acordo:

- abaixo de 18.5 abaixo do peso
- entre 18.5 e 25: peso ideal
- 25 até 30: sobrepeso
- 30 ate 40: obesidade
- acima de 40: obsidade mórbida
'''

peso = float(input('Peso: '))
altura = float(input('Altura: '))
imc = peso / (altura**2)

if imc <18.5:
    print('abaixo do peso')
elif imc >=18.5 and imc <25:
    print('peso ideal')
elif imc >=25 and imc <30:
    print('sobrepeso')
elif imc >=30 and imc <40:
    print('obesidade')
else:
    print('obsidade mórbida')
    