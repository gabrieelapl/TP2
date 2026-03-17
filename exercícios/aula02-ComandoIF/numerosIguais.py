import os
os.system('cls')

num1 = float(input("Digite o número 1"))
num2 = float(input("Digite o número 2"))

if num1 > num2:
    divisao = num1/num2
    print(f"O valor da divisão é: {divisao}")

elif num2 > num1:
    divisao = num2/num1
    print(f"O valor da divisão é: {divisao}")

else:
    print("Os dois números são iguais")