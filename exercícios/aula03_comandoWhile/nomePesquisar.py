import os
os.system('cls')

nomes = ['Maria','João','Paulo','Magali']
for lista in nomes:
    print(lista)

buscar = 'João'
nomes = ['Maria','João','Paulo','Magali']
for lista in nomes:
    if lista == buscar:
        print(f"nome encontrado {buscar}")
        break
    else:
        print(f"nome não encontrado {buscar}")