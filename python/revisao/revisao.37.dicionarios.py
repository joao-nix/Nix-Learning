'''Seu objetivo:
1. Exibir o nome do estudante.
2. Exibir o curso e o período.
3. Adicionar uma chave "universidade" com o valor "FHO".
4. Atualizar a idade para 21.
5. Remover a chave "periodo".
6. Utilizar for e items() para exibir todas as informações restantes.
7. Verificar se a chave "curso" existe.
Desafio extra: tente descobrir o que acontece quando você utiliza estudante["matricula"] 
sem essa chave existir. Depois compare com estudante.get("matricula").
'''

estudante = {
    "nome": "Carlos",
    "idade": 20,
    "curso": "Sistemas de Informação",
    "periodo": 2
}

print(estudante["nome"]) #nome
print(estudante["curso"], estudante["periodo"]) #curso e periodo

estudante["universidade"] = "FHO"
estudante["idade"] = 21

estudante.pop("periodo")

for chave, valor in estudante.items():
    print(chave, valor)

if "curso" in estudante:
    print("A chave existe")
else:
    print("A chave não existe")

estudante.get("matricula")
