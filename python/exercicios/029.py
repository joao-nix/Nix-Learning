'''AULA 10 Escreva um programa que leia a velocidade de um carro.
 Se ele ultrapassar 80km/h, mostre uma mensagem dizendo que ele foi multado.
 A multa vai custar R$7,00 por cada km acima do limite'''

v = float(input('O veiculo foi registrado em quantos Km/h? '))
if v > 80:
    print(f'O veiculo ultrapassou o limite de velocidade! A multa é de R$ {(v - 80)*7:.2f}.')
else:
    print(f'Você está dentro do limite! Tenha um bom dia!')