import os
os.system('cls')

# exemplo for utilizando lista de valores pré definidos

frutas = ['banana','abacaxi','morango','kiwi','manga']
for lista in frutas:
    print(lista)

buscar = 'banana'
frutas = ['banana','abacaxi','morango','kiwi','manga']
for lista in frutas:
    if lista == buscar:
        print(f"fruta encontrada {buscar}")
        break
    else:
        print(f"fruta não encontrada {buscar}")