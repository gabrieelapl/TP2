num = float(input("Digite o número: "))
exp = float(input("digite o expoente: "))

#Potência utilizando operador
pot = num ** exp

#Potência utilizando função math
pote = pow(num,exp)

print(f"O resultado da potência pot é: {pot}")
print(f"O resultado da potência pote é: {pote}")