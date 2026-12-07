
produtos = ['Fogão', ' Geladeira', 'Kindle', 'Som']

for i in range(len(produtos)):
    produtos[i] = produtos[i].strip().upper()

print(produtos)



numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

for numero in numeros[:]:
    if numero % 2 != 0:
        numeros.remove(numero)

print(numeros)



numeros = []

for i in range(10):
    numero = int(input("Digite um número: "))
    numeros.append(numero)

print("Ordem invertida:")

for i in range(9, -1, -1):
    print(numeros[i])



notas = []
soma = 0

for i in range(4):
    nota = float(input("Digite uma nota: "))
    notas.append(nota)
    soma = soma + nota

media = soma / 4

print("Notas:", notas)
print("Média:", media)



temperaturas = []

meses = ["Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho",
         "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"]

soma = 0

for i in range(12):
    temperatura = float(input("Digite a temperatura de " + meses[i] + ": "))
    temperaturas.append(temperatura)
    soma = soma + temperatura

media = soma / 12

print("Média anual:", media)
print("Temperaturas acima da média:")

for i in range(12):
    if temperaturas[i] > media:
        print(meses[i], "-", temperaturas[i], "graus")
