salarioMensal = float(input("Digite o salário mensal do servidor público: "))
porcentagem = float(input("Digite a porcentagem de aumento do salário do servidor público: "))

novosalario = (salarioMensal * porcentagem)/100 + salarioMensal
print(f"O novo salário do servidor público é: {novosalario}")