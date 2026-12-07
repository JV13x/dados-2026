
'''
try:
    temperatura = int(input("Qual é a temperatura?"))
    if temperatura <-50:
        raise ValueError("Temepratura abaixo do limite!")
    elif temperatura >60:
        raise ValueError("Temepratura acima do limite!")
    else:
        print("Temperatura válida!")
except ValueError as erro:
        print("ERRO. Somente números são permitidos!")
'''


produtos = []
quantidades = []

resposta = "s"

while resposta == "s":

    try:
        nome = input("Digite o nome do produto: ").strip()

        if nome == "":
            raise ValueError("O nome do produto não pode ficar vazio!")

        quantidade = int(input("Digite a quantidade em estoque: "))

        if quantidade < 0:
            raise ValueError("A quantidade não pode ser negativa!")

        elif quantidade > 1000:
            raise ValueError("A quantidade não pode ser maior que 1000!")

        produtos.append(nome)
        quantidades.append(quantidade)

        print("Produto cadastrado com sucesso!")

    except ValueError as erro:
        print("Erro:", erro)

    resposta = input("Deseja cadastrar outro produto? (S/N): ").lower()


print("\nProdutos cadastrados:")

total = 0

for i in range(len(produtos)):
    print(produtos[i], "-", quantidades[i])
    total = total + quantidades[i]

print("Total de produtos em estoque:", total)
