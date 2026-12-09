#Função com mais de um retorno

def operacoes(a,b):
    return a+b, a-b, a/b, a*b
soma, sub, mult, div = operacoes(10,2)

print(f"soma: {soma}")
print(f"subtração: {sub}")
print(f"multiplicação: {mult}")
print(f"divisão: {div}")

print("\n")

def operacoes1(a,b):
    return [a+b, a-b, a/b, a*b]   
div = operacoes1(10,2)
print(f"divisão: {div[3]}")
