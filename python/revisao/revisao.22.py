'''07/09/2026 19;55
Próximo desafio: múltiplos parâmetros + retorno

Agora vamos fazer algo um pouco mais interessante.

Crie:

calcular_media(n1, n2, n3)

A função deve:

Receber 3 notas
Calcular a média
Retornar a média
Fora da função, você deve verificar se o aluno foi aprovado

Regras:

média >= 6 → Aprovado
média < 6 → Reprovado

Exemplo:

media = calcular_media(7, 8, 5)

print(media)

→ 6.666...

E depois:

Aprovado
⚠️ Regra do desafio

A função só calcula e retorna a média.

Ela não pode fazer:

input()

nem:

print("Aprovado")

A decisão de aprovado/reprovado fica fora da função.'''

def calcular_media(n1, n2, n3):
    media = (n1 + n2+ n3)/3
    return media

n1 = int(input('Insira a primeira nota: '))
n2 = int(input('Insira a segunda nota: '))
n3 = int(input('Insira a terceira nota: '))
situacao_do_aluno = calcular_media(n1, n2, n3)

if situacao_do_aluno >= 6:
    print('Aprovado!')
else:
    print('Reprovado!')
    