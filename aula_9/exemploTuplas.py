#permite armazenar variios valores em uma variavel, é imutavel, mais rapido que alista e ocupa menos espaço

'''pessoas = ("joao",23,"Solteiro",("Programador","Java"))
print(type)
print(len(pessoas))
print(pessoas[0],pessoas[1],pessoas[2],pessoas[3][0])

print(id(pessoas))
pessoa_antiga=pessoas
pessoas = pessoas + ('joao@gmail.com',)
print(id(pessoas))
print(pessoa_antiga)
print(pessoas)'''

'''times = ("Botafogo","Barcelona","Borussia","Bayern")
#Ordem crescente
print(sorted(times))
#Ordem inversa dos elementos
print(tuple(reversed(times)))
#ordem decrescente
print(sorted(times,reversed=True))'''

times = ("Botafogo","Barcelona","Borussia","Bayern")
times2 = ((1,"Botafogo"),(2,"Barcelona"),(3,"Borussia"),(4,"Bayern"))
print(sorted(times2, key=lambda time:time[0], reverse=True))