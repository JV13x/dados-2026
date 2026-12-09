
numeros = (12, 7, 25, 8, 42, 15, 30, 3, 18, 21)

quantidade = len(numeros)

maior = max(numeros)
menor = min(numeros)

soma = sum(numeros)
media = soma / quantidade


pares = 0
impares = 0

for numero in numeros:
    if numero % 2 == 0:
        pares += 1
    else:
        impares += 1


maiores_20 = 0
menores_10 = 0

for numero in numeros:
    if numero > 20:
        maiores_20 += 1

    if numero < 10:
        menores_10 += 1


print("Quantidade de elementos:", quantidade)
print("Maior número:", maior)
print("Menor número:", menor)
print("Soma:", soma)
print("Média:", media)
print("Quantidade de pares:", pares)
print("Quantidade de ímpares:", impares)
print("Números maiores que 20:", maiores_20)
print("Números menores que 10:", menores_10)
