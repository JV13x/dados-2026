paises = ['Brasil','Estados Unidos','China','Bolívia']
pais = input("Insira um país que será removido: ")



for i in paises:
    if i == pais:
        paises.remove(pais)
        break
print(paises)        