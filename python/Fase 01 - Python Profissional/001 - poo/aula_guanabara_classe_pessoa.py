'''Aula Guanabara Mundo 4: criando classes e objetos.'''

#declaração de classe
class Pessoa:
    def __init__(self): #metodo construtor
        #atributos de instancia
        self.nome = ""
        self.idade = 0

    #metodo de instancia
    def aniversario(self):
        self.idade += 1

    def mensagem(self):
        return f"{self.nome} é uma pessoa e tem {self.idade} anos de idade"

#declaraçãode objeto
jao = Pessoa()
jao.nome = "Nix"
jao.idade = 18
jao.aniversario() #vai fazer com que aumente 1 ano de idade
print(jao.mensagem())
