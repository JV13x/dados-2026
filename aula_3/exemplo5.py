entrada = input("Digite o horário (HH:MM): ")
horas, minutos = entrada.split(":")
horas = int(horas)
minutos = int(minutos)

hora_float = horas + (minutos / 60)
if 13 <= hora_float <= 14:
    print(f"{horas}:{minutos} -> Horário de almoço")
else:
    print(f"{horas}:{minutos} -> Horário normal")
