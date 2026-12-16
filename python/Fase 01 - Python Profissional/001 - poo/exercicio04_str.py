'''Exercício 4: método especial __str__ para o print() do objeto mostrar bonito.'''

class Entrega:
    def __init__(self, plataforma, valor):
        self.plataforma = plataforma
        self.valor = valor

    def adicionar_bonus(self, bonus):
        self.valor += bonus

    def resumo(self): #é o metodo que imprime na mesma hora em que vc o chama
        print(f"{self.plataforma}: R$ {self.valor:.2f}")
    
    def __str__(self): #serve pro python retornar o valor quando alguem der print()
        return f"{self.plataforma}: R$ {self.valor:.2f}"
        

total = 0
entregas = [Entrega("ifood", 25), Entrega("99", 43), Entrega("ifood", 120)]
for entrega in entregas:
    print(entrega)
    total += entrega.valor
print(f"total: R$ {total}")
