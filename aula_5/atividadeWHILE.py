'''
senha = ""
tentativas = 0

while senha != "123":
    senha = input("Digite a senha: ")
    
    if senha != "123":
        tentativas += 1
        if tentativas == 3:
            print("Senha bloqueada")
            break
else:
    print("Acesso permitido")
    
'''
numero = 1

while numero <= 10:
    if numero % 2 == 0:
        print(numero)
    numero += 1

while True:
    numero = int(input("Digite um numero: "))
    if numero == 0:
        break
    print(f"Numero é :{numero}")
print("Fim")