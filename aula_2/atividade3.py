horas_normais = float(input("digite o numero de horas trabalhadas no ano: "))
horas_extras = float(input("digite o numero de horas extras trabalhadas no ano: "))
salario_anual = (horas_normais * 10.00) + (horas_extras * 15.00)
print(f"seu salario anual é de : R$ {salario_anual:.0f}")