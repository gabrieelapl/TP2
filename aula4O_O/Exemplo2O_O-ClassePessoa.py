class Pessoa:
    def __init__(self,nome,idade):
        self.nome = nome
        self.idade = idade

    # método calcular idade
    def calcularIdade(self):
        anoAtual = int(input("Digite o ano atual: "))
        return anoAtual - self.idade
    
# instanciar objeto da classe pessoa
p = Pessoa('Gabriela', 19)
print(p.calcularIdade())
pe = Pessoa("Isaac", 10)
print(f"Voce {pe.nome} nasceu {pe.calcularIdade()}")