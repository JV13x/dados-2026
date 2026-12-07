try:
    numero = int(input("Digite um numero: "))
    print(60/numero)
except ZeroDivisionError:
    print("Não é possivel dividir por zero!!")
    
try:
    numeros=[20,50,90]
    print(numeros[3])
except IndexError:
    print("Tentativa de acesso a um iondice fora da faixa do vetor")


    
    


