import os
os.system('cls')

altura = float(input("Digite sua altura: "))
sexo = input("Digite seu sexo (M ou F): ")

if sexo == "M" or sexo == "m":
    pesoideal = (72.7 * altura)-58
    print(f"Seu peso ideal é {pesoideal:.2f} e seu sexo é {sexo}")
else:
    pesoideal = (62.1 * altura)-44.7
    print(f"Seu peso ideal é {pesoideal:.2f} e seu sexo é {sexo}")