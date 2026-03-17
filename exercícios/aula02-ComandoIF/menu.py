import os
os.system('cls')

num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))

print("1. Média ponderada, com pesos 2 e 3, respectivamente \n 2. Quadrado da soma de dois números \n 3. Cubo do menor número")

opcao = input("Escolha uma opção do menu acima (1, 2 ou 3): ")

if opcao == 1:
    media = (num1 * 2 + num2 * 3)/5
    print(f"O cálculo da média ponderada é: {media}")
if opcao == 2:
    soma = num1 + num2
    quadrado = pow(soma,2)
    print(f"O quadrado da soma é: {quadrado}")
if opcao == 3:
    if num1 < num2:
        cubo = pow(num1,3)
        print(f"O cubo é: {cubo}")
    else:
        cubo = pow(num2,3)
        print(f"O cubo é: {cubo}")
else:
    print("Opção inválida")