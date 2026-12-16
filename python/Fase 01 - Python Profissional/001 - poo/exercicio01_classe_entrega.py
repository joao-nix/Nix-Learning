'''Exercício 1: cria uma classe Entrega com atributos plataforma e valor, e um método resumo() que imprime algo tipo "iFood: R$ 25.50". Cria dois objetos, um de cada plataforma, e chama o método nos dois.'''

class Entrega:
    def __init__(self, plataforma, valor):
        self.plataforma = plataforma
        self.valor = valor
    def resumo(self):
        print(f"{self.plataforma}: R$ {self.valor:.2f}")

ifood = Entrega("ifood", 25)
entrega_99 = Entrega("99", 34)
ifood.resumo()
entrega_99.resumo()
