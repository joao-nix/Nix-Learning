'''10/09/2026 6.19
🧠 Desafio final — Mini sistema de notas

Crie 3 funções:

1️⃣ calcular_media(notas)

Recebe uma lista de notas e retorna a média.

Exemplo:

calcular_media([7, 8, 6])

→ 7.0

Não use sum().

2️⃣ verificar_situacao(media)

Recebe a média e retorna:

"Aprovado"

se media >= 6, ou:

"Reprovado"

caso contrário.

⚠️ Aqui quero return, não print().

3️⃣ analisar_notas(notas)

Essa vai receber a mesma lista e retornar duas informações:

maior nota
menor nota

Sem usar:

max()
min()
🔥 Programa principal

Depois faça o programa usar as três:

notas = [7, 8, 5, 9, 6]

media = calcular_media(notas)
situacao = verificar_situacao(media)
maior, menor = analisar_notas(notas)

print(f"Média: {media:.2f}")
print(f"Situação: {situacao}")
print(f"Maior nota: {maior}")
print(f"Menor nota: {menor}")

Resultado esperado:

Média: 7.00
Situação: Aprovado
Maior nota: 9
Menor nota: 5
Regras do chefão 👹
✅ 3 funções separadas
✅ parâmetros
✅ return
✅ for
✅ if
❌ sum()
❌ max()
❌ min()
❌ input() dentro das funções
❌ As funções não devem ficar dando print() dos resultados

Pode usar input() no programa principal, se quiser deixar as notas digitáveis.

Aqui quero ver principalmente se você consegue pensar:
"essa parte é responsabilidade dessa função, aquela parte é responsabilidade da outra".'''

#Mini Sistemas de Notas

def calcular_media(conjunto_notas):
    total_nota = 0
    for nota in conjunto_notas:
        total_nota += nota
    media = total_nota / (len(conjunto_notas))
    return media

def verificar_situacao(media):
    if media >= 6:
        return "Aprovado"
    else:
        return "Reprovado"

def analisar_notas(notas):
    maior = 0
    menor = 0
    for nota in notas:
        if nota > maior:
            maior = nota
        else:
            menor = nota
    return maior, menor

notas = list()
for c in range(5):
    notas.append(float(input("Insira uma nota: ")))

media = calcular_media(notas)
situacao = verificar_situacao(media)
maior, menor = analisar_notas(notas)

print(f"Média: {media:.2f}")
print(f"Situação: {situacao}")
print(f"Maior nota: {maior}")
print(f"Menor nota: {menor}")
