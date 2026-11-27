'''Exercício Python 083: Crie um programa onde o usuário digite uma expressão qualquer que use parênteses. 
Seu aplicativo deverá analisar se a expressão passada está com os parênteses abertos e fechados na ordem correta.
'''
pilha = []

expressao = str(input('Insira a expressão: '))

for testeparentese in expressao:
    if testeparentese == '(':
        pilha.append("(")
    elif testeparentese == '(' and len(pilha) == 0:
        print('A expressão está incorreta!')
        break
    elif testeparentese == ')':
        pilha.pop()
if len(pilha) == 0:
     print('A expressão está correta!')
else:
    print('A expressão está incorreta!')
