
votos = [0, 0, 0]
print("1 - Candidato X")
print("2 - Candidato Y")
print("3 - Branco")
print("0 - Encerrar Votação")

while True:
    opcao = int(input("\nDigite o número do seu voto: "))

    match opcao:
        case 0:
            break
        case 1:
            votos[0] += 1
        case 2:
            votos[1] += 1
        case 3:
            votos[2] += 1
            print("Voto em branco!")

total_votos = votos[0] + votos[1] + votos[2]



print(f"Total de votos: {total_votos}")

if total_votos > 0:
    print(f"Candidato X: {votos[0]} votos ({(votos[0] / total_votos) * 100:.1f}%)")
    print(f"Candidato Y: {votos[1]} votos ({(votos[1] / total_votos) * 100:.1f}%)")
    print(f"Brancos:     {votos[2]} votos ({(votos[2] / total_votos) * 100:.1f}%)")
else:
    print("Nenhum voto foi registrado.")
