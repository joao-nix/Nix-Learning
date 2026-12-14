'''Exercício: faz um programa que pede dois números e divide um pelo outro, tratando os dois erros acima. 
Testa digitando letra e digitando zero pra ver os tratamentos funcionando.'''

while True:
    try:
        n1 = int(input("n1: "))
        n2 = int(input("n2: "))
        print(n1/n2)
    except ValueError:
        print("Isso nao é um numero!")
        continue
    except ZeroDivisionError:
        print("Não da pra dividir por zero!")
        continue
    break
