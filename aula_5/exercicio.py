'''
numero = int(input("Digite um número: "))

for i in range(1, 11):
    print(numero, "x", i, "=", numero * i)

'''
'''
quantidade = int(input("Quantas pessoas deseja cadastrar? "))

maiores = 0
menores = 0

for i in range(quantidade):
    idade = int(input("Digite a idade: "))

    if idade >= 18:
        maiores = maiores + 1
    else:
        menores = menores + 1

print("Maiores de idade:", maiores)
print("Menores de idade:", menores)
'''
'''
soma = 0
quantidade = 0

resposta = "S"

while resposta == "S" or resposta == "s":
    numero = float(input("Digite um número: "))

    soma = soma + numero
    quantidade = quantidade + 1

    resposta = input("Deseja continuar? (S/s): ")

if quantidade > 0:
    media = soma / quantidade

    print("Soma dos números:", soma)
    print("Média dos números:", media)
else:
    print("Nenhum número foi digitado")
'''

'''
palavra = input("Digite uma palavra: ").lower()

palindromo = True

for i in range(len(palavra)):
    if palavra[i] != palavra[len(palavra) - 1 - i]:
        palindromo = False

if palindromo:
    print("É um palíndromo")
else:
    print("Não é um palíndromo")
'''
'''
texto = input("Digite um texto:")
texto_invertido=""
for caracter in texto:
    #print(caracter)
    texto_invertido = caracter + texto_invertido
if texto==texto_invertido:
    print("é um palíndromo!")
else:
    print("não é palíndromo!")

'''

palavra = input("Digite uma palavra: ").lower()

quantidade = 0

for letra in palavra:
    if letra in "aeiouáàâãéêíóôõú":
        quantidade = quantidade + 1

print("Quantidade de vogais:", quantidade)
