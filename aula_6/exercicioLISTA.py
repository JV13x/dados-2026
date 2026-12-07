paises = ["Brasil","França","Alemanha","Irã","Chile"]

pais =  input("Digite um pais: ")
for i in paises:
    if pais.lower() == i.lower():
        print("tem esse pais na lista")
        break
else:
    print("Não tem")