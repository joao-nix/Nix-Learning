#07 - escreva um program que pergunta a quantidade de km percorridos por um carro alugado e a quantidade de dias pelos quais ele foi alugado. calcule o preço a pagar, sabendo que o carro cusra r$60 por dia e r$0,15 por km rodado

km = float(input('Quantos km você percorreu com o carro: '))
dias = int(input('Quantos dias você utilizou o carro: '))
custo = (dias * 60) + (km * 0.15)
print(f'O total a pagar é de R${custo:.2f}.')