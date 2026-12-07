numeros =[1,2,3,4,5,6]
nums=list(set(numeros))
print(nums)

cores=["amarelo","verde","azul","vermelho","cinza"]
cores2 =["rosa","lilas","bege","roxo","preto"]
cores3=cores2
print(id(cores))
print(id(cores2))
print(id(cores3))

#print(sorted(cores))
cores.sort()
print(cores)