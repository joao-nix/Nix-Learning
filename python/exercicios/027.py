'''faça um program que leia o nome completo de uma pessoa. mostrando em sehuida o primeiro e o ultimo nome separadamente'''

nome = input('nome completo: ')
print(f'{nome}')
sep = nome.split()
print(f'Seu primeiro nome é {sep[0]} e seu último nome é {sep[-1]}')