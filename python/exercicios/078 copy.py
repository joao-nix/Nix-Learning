'''
lanche.append('coockie') adiciona ao fim da lista
lanche.insert(0,'coockie') abre espaço e coloca o cookie na posição 0 e reorganiza o numero das outras

apagar elementos
del lanche[3] remove pelo indice
lanche.pop(3) remove pelo indice
lanche.pop() -> elimina o ultimo item da lista
lanche.remove('pizza') remove pelo conteudo e tambem reorganiza os indices pois ele apaga totalmente
if 'pizzza' in lanche:
    lanche.remove('pizza')

criar listas a partir de range
valores =list(range(4,11))

ordenar lista
valores = [2,8,5,4,6,9,2]
valores.sort() -> vai ordenar em ordem crescente
valores.sort(reverse=True) -> vai ordenar na ordem decrescente

ler valor e colocar na lista
valores = list()
for cont in range(0, 5):
    valores.append(int(input('digite um valor: ')))
for c, v in enumerate(valores):
    print(f'na posição {c} encontrei o valor {v}!')
print('chguei ao final da lista')

listas se ligam uma na outra
a = [2,3,4,7]
b = a
b[2] = 8
print(a)
print(b)
amabas vao aparecer iguais pois no python liga as duas, para fazer uma copia de uma lista è:
a = [2,3,4,7]
b = a[:] #cria uma cópia
b[2] = 8
print(a)
print(b)

'''