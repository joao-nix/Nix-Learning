'''Palíndromo: pede uma palavra com input() e diz se ela é igual de trás pra frente (ex.: "ovo", "arara"). Você já tem a ferramenta do item 3.
Juntar de volta: pega a verso_lista e monta o verso de novo com as palavras separadas por "-". Dica: é o método inverso do split, apareceu no conceito.

'''

palavra = str(input())
if palavra[::-1] == palavra:
    print("é palindromo")
else:
   print("nao é palindromo")

verso = "há sorrisos que contém mais tristeza do que muitas lágrimas"
verso_lista = verso.split(" ")
print("-".join(verso_lista))
