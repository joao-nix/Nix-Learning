'''02/09/2026 - 23:49
Exercício 2 — Parâmetro

Crie:

saudacao("João")

que produza:

Olá, João!

Mas não coloque "João" dentro da função. O nome precisa vir pelo parâmetro.'''

def saudacao(nome):
    print(f"Olá {nome}!")

nome = input('insisra seu nome: ')
saudacao(nome)
