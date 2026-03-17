class Produto:
    def __init__(self,nome,preco,qtd):
        self.nome = nome
        self.preco = preco
        self.qtd = qtd
    
    # método mostrar info produtos
    def mostrar(self):
        print("nome produto: ", self.nome)
        print("Preço Produto: ", self.preco)
        print("Quantidade: ", self.qtd)
    
    # método calcular valor total
    def calcularTotal(self):
        valor_total = self.qtd * self.preco
        print(f"o valor total é: {round(valor_total,2)}")

#instanciar objetos e chamar os objetos da classe
prod = Produto("abacate",5,76)
prod.mostrar()
prod.calcularTotal()