opcao = int(input("\n 1- Tensão (em Volt) \n 2- Resistência (em Ohm) \n 3- Corrente (em Ampére) \n Escolha a opção: "))

match opcao:
    case 1:
        print("A opção escolhida foi a de tensão")
        R = float(input("Digite o valor da resistência: "))
        I = float(input("Digite o valor da corrente: "))
        U = R * I
        print(f"O valor da tensão é: {U}")
    case 2:
        print("A opção escolhida foi a de resistência")
        U = float(input("Digite o valor da tensão: "))
        I = float(input("Digite o valor da corrente: "))
        R = U / I
        print(f"O valor da resistência é: {R}")
    case 3:
        print("A opção escolhida foi a de corrente")
        U = float(input("Digite o valor da tensão: "))
        R = float(input("Digite o valor da resistência: "))
        I = U / R
        print(f"O valor da corrente é: {I}")
    case _:
        print("Opção inválida")


