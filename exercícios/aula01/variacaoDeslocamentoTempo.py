variacaoDeslocamento = float(input("Digite a variação do deslocamento do veículo em metros: "))
variacaoTempo = float(input("Digite a variação do tempo percorrido em segundos: "))

vm = variacaoDeslocamento / variacaoTempo
print(f"A velocidade média é: {vm} m/s")