'''O programa deve mostrar:

Quantas palavras tem o verso
Quantas vezes aparece a letra "a" (com e sem acento contam separado — repara nisso)
O verso invertido
O verso com "tristeza" trocado por "alegria"'''

verso = "há sorrisos que contém mais tristeza do que muitas lágrimas"
verso_lista = verso.split(" ")
print(verso_lista)
print(f"tem {len(verso_lista)} palavras")

print(verso.count("a"))

print(verso[::-1])

print(verso.replace("tristeza", "alegria"))
