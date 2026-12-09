def imprimir(n):
    for i in range(1, n + 1):
        linha = ""
        for j in range(i):
            linha = linha + str(i) + " "
            
        print(linha)

numero = int(input("Digite um número: "))

print(imprimir(numero))