opcao = input("Digite uma letra para conferir se é consoante ou vogal: ")

match opcao:
    case "A" | "a":
        print(f"A letra {opcao} é vogal")
    case "E" | "e":
        print(f"A letra {opcao} é vogal") 
    case "I" | "i":
        print(f"A letra {opcao} é vogal")
    case "O" | "o":
        print(f"A letra {opcao} é vogal")
    case "U" | "u":
        print(f"A letra {opcao} é vogal")
    case _:
        print(f"A letra {opcao} é consoante")