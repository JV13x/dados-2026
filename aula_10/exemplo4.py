
#Parametros nomeados
def cadastro(nome:str, idade:int):
    print(nome,idade)

cadastro(nome="joao", idade=20)

#Parametros com valor default

def saudar(nome="Visitante"):
    print(nome)
saudar()
saudar("joao")