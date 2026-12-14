'''Exercício: cria um programa que salva seus 3 versos favoritos num arquivo versos.txt, 
um por linha. 
Depois, num segundo passo do mesmo programa, lê o arquivo e mostra os versos numerados:'''

# escrever
with open("versos.txt", "w", encoding="utf-8") as arquivo:
    while True:
        verso = input("digite um verso, ou 'sair' para encerrar: ")

        if verso == "sair":
            break
        arquivo.write(verso + "\n") #pra salvar o conteudo se n fica vazio
    
# lendo
with open("versos.txt", "r", encoding="utf-8") as arquivo:
    conteudo = arquivo.readlines()

for numero, verso in enumerate(conteudo, start=1):
    print(f"{numero}. {verso.strip()}")
