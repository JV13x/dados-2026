def calcular_comissao(lista):
    comissao_quant_venda = 20*len(lista)
    comissao_percentual = 0.01*sum(lista)
    return comissao_quant_venda, comissao_percentual

vendas=[200,500,1000,2000,5000,3000]
print(calcular_comissao(vendas))
comissao1, comissao2 = calcular_comissao(vendas)
print("Comissão de quantidade: ", comissao1)
print("Comissão percentual: ", comissao2)

print("\n")
print("Comissão de quantidade de vendas: ",calcular_comissao(vendas)[0])
print("Comissão percentual: ",calcular_comissao(vendas)[1])


