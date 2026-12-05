'''01/09/26
3. Média
Peça 5 notas e calcule a média.
Depois diga:
Média: X
Aprovado
ou
Média: X
Reprovado
Considere aprovação >= 6.'''
somanota = 0
for c in range(5):
    nota = int(input('Insira nota: '))
    somanota += nota
media = somanota/5

if media >= 6:
    print(f"Média: {media:.2f}\nAprovado")
else:
    print(f"Média: {media:.2f}\nReprovado")
