'''Exercício 2: método adicionar_bonus(bonus) que soma o bônus no valor do objeto.'''

class Entrega:
    def __init__(self, plataforma, valor):
        self.plataforma = plataforma
        self.valor = valor

    def adicionar_bonus(self, bonus):
        self.valor += bonus

    def resumo(self):
        print(f"{self.plataforma}: R$ {self.valor:.2f}")

ifood = Entrega("ifood", 25)
ifood.adicionar_bonus(5)
entrega_99 = Entrega("99", 34)
ifood.resumo()
entrega_99.resumo()
