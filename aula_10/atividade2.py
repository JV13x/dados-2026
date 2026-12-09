def imprimir(n):
    for i in range(1, n + 1):
        linha = ""
        for j in range(1, i + 1):
            print(j)
        print()


numero = int(input("Digite um número: "))

imprimir(numero)