#Exemplo estrutura condicional IF - média

nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
media = (nota1 + nota2)/2

#comando IF = SE | elif = SENÃO SE | else = SENÃO
if media > 6.0:
    print(f"Aluno aprovado, a média é: {media:.2f}")

elif media > 5.0 and media < 6.0:
    print(f"O aluno está de exame. A média é: {media:.2f}")

else:
    print(f"Aluno reprovado, a média é: {media:.2f}")