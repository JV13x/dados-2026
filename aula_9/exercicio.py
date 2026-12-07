funcionarios = (
    ("Ana",5000),
    ("Cristina",9000),
    ("Arthur", 3500)
)
total=0
for f in funcionarios:
 #   print(f)
    print(f[1])
    total +=f[1]
print(total)

#Mostrar o total geral pago aos funcionarios

salarios = []

for f in funcionarios:
    salarios.append(f[1]) 

total = sum(salarios)      
print(f"Total: R$ {total}")