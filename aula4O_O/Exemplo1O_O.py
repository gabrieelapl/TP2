# criar classe carro

class Carro:
    # construtor da classe (quem dá início à atribuição dos atributos)
    def __init__(self,nome):
        self.nome = nome

        # método classe carro
    def acelerar(self):
        print(self.nome, "Está acelerando...")

# instanciando o objeto car da classe carro
car = Carro('Fusca')
print(car.nome)
car.acelerar()

c = Carro('Uno')
print(c.nome)
c.acelerar()