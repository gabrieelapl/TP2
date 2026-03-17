import os
os.system('cls')

#IF aninhado

print('$$$ Programa de Empréstimos $$$ \n Responda: 0 - NÃO | 1 - SIM')

neg = int(input("Possui nome negativo?"))

if neg == 1:
    print("Você não pode realizar empréstimo")
else:
    carteira_assinada = int(input("Você possui carteira assinada?"))
    if carteira_assinada == 0:
        print("Não pode realizar empréstimos")
    else:
        casa = (int(input("Você possui casa própria?")))
        if casa == 0:
            print("Não pode realizar empréstimos")
        else:
            print("Conceder o empréstimo")