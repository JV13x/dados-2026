linguagem = "Python"

for letra in linguagem:
    print(letra)
    
for i in range(5):
    print(i)

for _ in range(5):
    print("Aula")
    
for i in range(5):
    print(i,"Aula")
    
for i in range(1,6):
    print(i)
    if i == 3:  
        break
print("fim de programa")
    
for i in range(10,1,-1):
    print(i)
else:
    print("laço finalizado")
    

for i in range(1,6):
    if i == 3:  
        continue
    print(i)
print("fim de programa")

numero = int(input("Digite um número inteiro: "))

if numero < 0:
    print("Fatorial não existe para números negativos.")
else:
    fatorial = 1
    for i in range(1, numero + 1):
        fatorial *= i
        
    print(f"O fatorial de {numero} é {fatorial}")
