'''01/09/2026
3. Senha

Faça um programa que fique pedindo uma senha enquanto ela estiver errada.

A senha correta será:

1234

Quando acertar:

Acesso permitido!'''

senha = 1234
tsenha = 0
while tsenha != senha:
    tsenha = int(input("Insira a senha correta: "))
print("Acesso permitido!")
