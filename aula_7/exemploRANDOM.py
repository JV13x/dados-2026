import random 

numero_secreto = random.randint(1,100)
tentativas = 0

print("Tentativa de acerto do numero")

while True:
    palpite = int(input("Digite seu palpite: "))
    tentativas +=1
    
    if palpite == numero_secreto:
        print(f"Acertou!\nTentativas utilizadas: {tentativas}")
        break
    elif palpite > numero_secreto:
        print("O numero é menor")
    else:
        print("o numero é maior")
    
