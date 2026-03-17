poluicao = int(input("Digite o índice de poluição: "))

match poluicao:
    case 0 | 1 | 2:
        print(f"O índice {poluicao} é considerado aceitável")
    case 3 | 4 | 5:
        print(f"O índice {poluicao} tem que suspender atividades grupo 1")
    case 6 | 7 | 8:
        print(f"O índice {poluicao} tem que suspender atividades grupo 2")
    case _:
        print(f"O índice {poluicao} tem que suspender atividades de todos os grupos")