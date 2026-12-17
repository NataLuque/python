# Lista de enteros
numeros = [3, 7, 1, 9, 4]

# Lista de cadenas
frutas = ["manzana", "pera", "uva"]

# Lista mixta (tipos diferentes)
mixto = [42, "hola", True, 3.14]

# Lista vacía
vacia = []

'''
Salida:
[3, 7, 1, 9, 4]
["manzana", "pera", "uva"]
[42, "hola", True, 3.14]
[]
'''


frutas = ["manzana", "pera", "uva", "piña"]
#          [0]         [1]      [2]     [3]
print(frutas[0])   # primer elemento
print(frutas[1])   # segundo elemento
print(frutas[3])   # cuarto elemento
'''
Salida:
manzana
pera
piña
'''

frutas = ["manzana", "pera", "uva", "piña"]
#          [-4]        [-3]     [-2]    [-1]
print(frutas[-1])  # último elemento
print(frutas[-2])  # penúltimo
print(frutas[-4])  # primero
'''
Salida:
piña
uva
manzana
'''

nums = [10, 20, 30, 40, 50]
print(nums[1:4])   # posiciones 1, 2, 3
print(nums[:3])    # desde el inicio hasta la 2
print(nums[2:])    # desde la 2 hasta el final
'''
Salida:
[20, 30, 40]
[10, 20, 30]
[30, 40, 50]
'''

nums = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(nums[::2])   # de 2 en 2 (pares)
print(nums[1::2])  # de 2 en 2 (impares)
print(nums[::-1])  # invertida
'''
▶ Salida:
[0, 2, 4, 6, 8]
[1, 3, 5, 7, 9]
[9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
'''