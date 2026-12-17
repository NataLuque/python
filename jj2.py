frutas = ["manzana", "pera", "uva"]
frutas.append("piña")
print(frutas)
'''
▶ Salida:
["manzana", "pera", "uva", "piña"]
'''

frutas = ["manzana", "pera", "uva"]
frutas.insert(1, "kiwi")
print(frutas)
'''
▶ Salida:
["manzana", "kiwi", "pera", "uva"]
'''

frutas = ["manzana", "pera", "uva", "pera"]
frutas.remove("pera")  # solo quita la primera
print(frutas)
'''
▶ Salida:
["manzana", "uva", "pera"]
'''

frutas = ["manzana", "pera", "uva"]
eliminado = frutas.pop(1)
print("Quitado:", eliminado)
print("Lista:", frutas)
'''
▶ Salida:
Quitado: pera
Lista: ["manzana", "uva"]
'''

nums = [5, 2, 8, 1, 9, 3]
nums.sort()
print(nums)
nums.sort(reverse=True)
print(nums)
'''
▶ Salida:
[1, 2, 3, 5, 8, 9]
[9, 8, 5, 3, 2, 1]
'''

nums = [1, 2, 3, 4, 5]
nums.reverse()
print(nums)
'''
▶ Salida:
[5, 4, 3, 2, 1]
'''

letras = ["a", "b", "a", "c", "a", "b"]
print(letras.count("a"))
print(letras.count("b"))
print(letras.count("z"))
'''
▶ Salida:
3
2
0
'''

frutas = ["manzana", "pera", "uva", "pera"]
print(frutas.index("pera"))    # primera "pera"
print(frutas.index("manzana"))
'''
▶ Salida:
1
0
'''

original = [1, 2, 3]
copia = original.copy()
original.clear()
print("Original:", original)
print("Copia:", copia)
'''
▶ Salida:
Original: []
Copia: [1, 2, 3]
'''

cuadrados = [n*n for n in range(1, 6)]
print(cuadrados)
'''
▶ Salida:
[1, 4, 9, 16, 25]
'''

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
pares = [n for n in numeros if n % 2 == 0]
print(pares)
'''
▶ Salida:
[2, 4, 6, 8, 10]
'''

palabras = ["hola", "mundo", "python"]
mayusculas = [p.upper() for p in palabras]
print(mayusculas)
'''
▶ Salida:
['HOLA', 'MUNDO', 'PYTHON']
'''

multiplos_3 = [n for n in range(1, 21) if n % 3 == 0]
print(multiplos_3)
'''
▶ Salida:
[3, 6, 9, 12, 15, 18]
'''