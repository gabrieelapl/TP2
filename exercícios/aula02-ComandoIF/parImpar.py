import os
os.system('cls')

num = int(input("Digite um número inteiro positivo: "))
restoDivisao = num % 2 

if restoDivisao == 0:
    pot = pow(num,2)
    print(f"O número é par e seu quadrado é {pot}")

else:
    pot = pow(num,3)
    print(f"O número é ímpar e seu cubo é {pot}")

