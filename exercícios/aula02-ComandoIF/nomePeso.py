import os
os.system('cls')

nome1 = input("Digite o nome da primeira pessoa: ")
peso1 = float(input("Agora digite o peso da primeira pessoa: "))
nome2 = input("Digite o nome da segunda pessoa: ")
peso2 = float(input("Agora digite o peso da segunda pessoa: "))

if peso1 > peso2:
    print(f"A pessoa {nome1} é mais pesada do que a pessoa {nome2}. Com {peso1}kg")
elif peso2 > peso1:
    print(f"A pessoa {nome2} é mais pesada do que a pessoa {nome1}. Com {peso2}kg")
else:
    print("As duas pessoas possuem o mesmo peso")