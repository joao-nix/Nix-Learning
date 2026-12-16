'''Exercício 3: lista de objetos Entrega, percorrer com for chamando resumo() e somando o total do dia.'''

class Entrega:
    def __init__(self, plataforma, valor):
        self.plataforma = plataforma
        self.valor = valor

    def adicionar_bonus(self, bonus):
        self.valor += bonus

    def resumo(self):
        print(f"{self.plataforma}: R$ {self.valor:.2f}")

total = 0
entregas = [Entrega("ifood", 25), Entrega("99", 43), Entrega("ifood", 120)]
for entrega in entregas:
    entrega.resumo()
    total += entrega.valor
print(f"total: R$ {total}")
