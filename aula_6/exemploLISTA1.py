''' 
lista1=[]
lista2 = list()

numero =[1,2,3,4,5]
print(numero[0])

nomes=["Ana","Roberto","Carlos"]

procurar= input("Digite o nome a ser procurado: ")

for nome in nomes:
    if procurar ==nome:
        print("Nome encontrado")
        break
else:
    print("Nome não encontrado")
'''   
    
frutas = ["laranja","abacate","morango","ameixa"]
print(frutas[::-1])
'''
numeros = [1,2,3,4,5]
print(numeros[::-1])

for i, fruta in enumerate(frutas):
    print(i,fruta)
'''    

    
#.APPEND 

frutas.append("manga")

#INSERT

frutas.insert(5,"uva")

#POP remove o ultimo elemento da lista

frutas.pop()

#DEL deleta um elemento da lista

del frutas [0]

print(frutas)