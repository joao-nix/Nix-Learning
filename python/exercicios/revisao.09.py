'''01/09/2026
4. Fatorial 👀
Peça um número e calcule o fatorial usando for.
Exemplo:
5! = 120
Porque:
5 × 4 × 3 × 2 × 1 = 120
Não pode usar math.factorial().'''

numero = int(input('Insira um número: '))
fatorial = 1
for c in range(numero,0,-1):
    fatorial = fatorial * c
print(fatorial)
