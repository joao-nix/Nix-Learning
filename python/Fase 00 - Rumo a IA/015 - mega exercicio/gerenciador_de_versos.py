# Gerenciador de Versos - mega exercicio que fecha a Fase 00
# Junta: menu com while, arquivos (a/r), strings, conjuntos, dicionarios e excecoes

while True:
    #menu com as opções
    print("Sistema de Versos\n")
    print("1 - Adicionar verso\n" \
    "2 - Listar versos\n" \
    "3 - Buscar palavra\n" \
    "4 - Estatisticas\n" \
    "5 - Sair")

    try:
        opcao = int(input("\nDigite a opção: "))
    except ValueError:
        print("Isso não é uma das opções!")
        continue #serve pra voltar do começo do while caso a pessoa tenha informado errado

    if opcao == 1:
        #escrevendo no arqeuivo e gerando ele caso nao exista ainda
        with open("Sistema de Versos.txt", "a", encoding="utf-8")as arquivo:
            verso = input("Digite seu verso: ")
            arquivo.write(verso + "\n")


    elif opcao == 2:
        try:
            #lendo o arqeuivo
            with open("Sistema de Versos.txt", "r", encoding="utf-8")as arquivo:
                conteudo = arquivo.readlines()
            for numero, verso in enumerate(conteudo, start=1):
                print(f"{numero}. {verso.strip()}")
        except FileNotFoundError:
            print("Ainda não foi cadastrado nenhum verso!")

    elif opcao == 3:
        try:
            palavra = input("Digite o que procura: ").lower()
            with open("Sistema de Versos.txt", "r", encoding="utf-8")as arquivo:
                conteudo = arquivo.readlines()
                aux = 0
                for numero, verso in enumerate(conteudo, start=1):
                    if palavra in verso.lower():
                        print(verso.strip())
                        aux += 1
                if aux == 0:
                    print("Nada encontrado.")
        except FileNotFoundError:
            print("Ainda não foi cadastrado nenhum verso!")

    elif opcao == 4:
        try:
            estatiscas = {} #dicionario pra guardar quantas x aparece cada palavra
            conjunto_palavras = set() #conjunto pra guardar todas as palvras e usar pra saber quantas palavras foram escritas
            total_palavras = 0
            total_versos = 0 

            with open("Sistema de Versos.txt", "r", encoding="utf-8")as arquivo:
                conteudo = arquivo.readlines()
            for numero, verso in enumerate(conteudo, start=1):
                verso_split = verso.lower().split() #deixando o verso minusculo e separado por palavras
                total_versos += 1
                total_palavras += len(verso_split)
                for palavras in verso_split:
                    conjunto_palavras.add(palavras)
                    if palavras in estatiscas:
                        estatiscas[palavras] += 1
                    else:
                        estatiscas[palavras] = 1
            print(f"Total de versos: {total_versos}")
            print(f"Total de palavras: {total_palavras}")
            print(f"Palavras diferentes: {len(conjunto_palavras)}")
            
            #procurando palavra mais repetida
            palavra_mais_repetida = "A"
            qntd_palavra_mais_repetida = 0
            for chave, valor in estatiscas.items():
                if valor > qntd_palavra_mais_repetida:
                    palavra_mais_repetida = chave
                    qntd_palavra_mais_repetida = valor
            print(f"Palavra mais repetida: {palavra_mais_repetida} aparecendo {qntd_palavra_mais_repetida} vezes")
        except FileNotFoundError:
            print("Ainda não foi cadastrado nenhum verso!")
            
    elif opcao == 5:
        break

    else:
        print("Erro! Informe uma opção valida!")
