aluno = {
    "nome":"Antonio",
    "idade":15,
    "curso":"Programação"
}

#print(aluno["idade"])
aluno['curso'] = 'Programação em Python'
aluno['peso'] = 80
aluno['ativo'] = True

#for a in aluno.values():
#    print(f'{a}')
aluno.update({"bairro":"Centro","uf":"RJ"})
#print(aluno.get({"nome"})

for n in aluno.keys():
    print(n)  
print("\n") 
for n in aluno.values():
    print(n)
print("\n") 
for chave, valor in aluno.items():
    print(chave,valor)
print("\n") 

aluno2={}
aluno2["nome"]= input("Digite o seu nome")