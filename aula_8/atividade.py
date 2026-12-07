#Criar um algoritmo que leia uma idade e caso o usuario
#digite letra, idade negativas e acima de 130
'''
import traceback # traz o erro com a função print_exc
try:
    idade = int(input("digite a idade: "))
    print(idade)
    if idade < 0 or idade > 130:
        raise ValueError("idade invalida")#rise é usado para minhas regras/erro de negocio cria uma classe
        
except ValueError as erro:
    #traceback.print_exc()
    print("erro:",erro)
    print("Nao é numero")
'''



#Criar um algoritmo que leia uma idade e caso o usuário
#digite letra, idades negativas e acima 130
import traceback
try:
    idade = int(input("Digite a idade:"))
    if idade < 0  or idade > 130:
         raise ValueError("Idade deve ser entre 0 e 130!")
    print("idade correta!")
    print("Continuando programa......")
except ValueError as erro:
     if "invalid literal for int()" in str(erro):
         print("Você digitou um caracter")
     else:
        print("Erro:", erro)

     #traceback.print_exc()

