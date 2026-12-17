pelis = ["it", "odio", "amor", "paz", "gula"]
print(pelis[0])
print(pelis[-1])
pelis.append("soledad")
pelis.sort()
print(pelis)
'''
Imprime el primer y el último elemento.
Agrega una más con append().
Ordena la lista e imprímela.
it
gula
['amor', 'gula', 'it', 'odio', 'paz', 'soledad']
'''

dic = {"nombre": "nataya", "codigo": "2202", "promedio": "5"}
print(dic["nombre"], dic["promedio"])
dic["ciudad"] = "Bogotá"
for k, v in dic.items(): print(k, "→", v)
'''
Imprime el nombre y el promedio.
Agrega la clave ciudad.
Recorre el diccionario con .items() e imprime cada par.

nataya 5
nombre → nataya
codigo → 2202
promedio → 5
ciudad → Bogotá
'''

cuadrados = [n*n for n in range(1, 11)]
impares = [n for n in range(1, 21) if n % 2 != 0]
print(cuadrados)
print(impares)
'''
Los cuadrados de los números del 1 al 10.
Solo los números impares del 1 al 20.
[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
[1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
'''

letras = ['a','b','a','c','b','a','d']
print(letras.count("a"))
print(letras.index("c"))
sin_duplicados = list(set(letras))
print(sin_duplicados)
'''
¿Cuántas veces aparece 'a'? (usa count())
¿En qué posición está la primera 'c'? (usa index())
Elimina duplicados convirtiéndola a set y de vuelta a list.
3
3
['b', 'c', 'd', 'a']
'''

notas = {"Cálculo": [3.5, 4.0, 3.8], "Física": [4.2, 4.5], "Prog": [4.8, 5.0]}
for m, ns in notas.items(): print(m, sum(ns)/len(ns))
'''
Calcula el promedio de cada materia.
Imprime qué materia tiene el promedio más alto.
Cálculo 3.766666666666667
Física 4.35
Prog 4.9
'''
