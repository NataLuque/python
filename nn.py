# Definir una matriz 3x3
mat = [
    [1, 2, 3],  # fila 0
    [4, 5, 6],  # fila 1
    [7, 8, 9]   # fila 2
]
print(mat)       # lista de listas
print(mat[1])    # fila 1 completa
'''
▶ Salida:
[[1, 2, 3], [4, 5, 6], [7, 8, 9]]
[4, 5, 6]
'''

mat = [[1, 2, 3],
       [4, 5, 6],
       [7, 8, 9]]
print(mat[0][2])  # fila 0, columna 2
print(mat[1][1])  # fila 1, columna 1
print(mat[2][0])  # fila 2, columna 0
'''
1	2	3
4	5	6
7	8	9
▶ Salida:
3
5
7
'''

mat = [[1, 2, 3],
       [4, 5, 6],
       [7, 8, 9]]
print(mat[0])  # fila 0 completa
print(mat[1])  # fila 1 completa
print(mat[-1]) # ultima fila
'''
1	2	3
4	5	6
7	8	9
▶ Salida:
[1, 2, 3]
[4, 5, 6]
[7, 8, 9]
'''

mat = [[1, 2, 3],
       [4, 5, 6],
       [7, 8, 9]]
# Columna 1 (la del medio)
col1 = [mat[i][1] for i in range(3)]
print(col1)
'''
1	2	3
4	5	6
7	8	9
▶ Salida:
[2, 5, 8]
'''

mat = [[1, 2, 3],
       [4, 5, 6],
       [7, 8, 9]]
print("Filas:", len(mat))
print("Columnas:", len(mat[0]))
print("Total elementos:", len(mat) * len(mat[0]))
'''
▶ Salida:
Filas: 3
Columnas: 3
Total elementos: 9
'''

mat = [[1, 2, 3],
       [4, 5, 6],
       [7, 8, 9]]
for fila in mat:
    print(fila)
'''
▶ Salida:
[1, 2, 3]
[4, 5, 6]
[7, 8, 9]
'''

mat = [[1, 2, 3],
       [4, 5, 6],
       [7, 8, 9]]
for i in range(len(mat)):
    for j in range(len(mat[i])):
        print(f"[{i}][{j}] = {mat[i][j]}")
'''
▶ Salida:
[0][0] = 1
[0][1] = 2
[0][2] = 3
[1][0] = 4
[1][1] = 5
[1][2] = 6
[2][0] = 7
[2][1] = 8
[2][2] = 9
'''

mat = [[1, 2, 3],
       [4, 5, 6],
       [7, 8, 9]]
for i, fila in enumerate(mat):
    for j, val in enumerate(fila):
        print(f"mat[{i}][{j}] = {val}")
'''   
▶ Salida:
mat[0][0] = 1
mat[0][1] = 2
... (y así para todos)
'''

mat = [[1, 2, 3],
       [4, 5, 6],
       [7, 8, 9]]
total = 0
for fila in mat:
    for elemento in fila:
        total += elemento
print("Total:", total)
'''
▶ Salida:
Total: 45
'''

mat = [[1, 2, 3],
       [4, 5, 6],
       [7, 8, 9]]
mat[1][1] = 99  # cambiar el centro
print(mat[1])
'''
▶ Salida:
[4, 99, 6]
'''
mat = [[1, 2, 3],
       [4, 5, 6],
       [7, 8, 9]]
mat[0] = [10, 20, 30]  # reemplazar fila 0
print(mat)
'''
▶ Salida:
[[10, 20, 30], [4, 5, 6], [7, 8, 9]]
'''

# INCORRECTO: filas compartidas
mal = [[0] * 3] * 3
mal[0][0] = 99
print("Incorrecto:", mal)

# CORRECTO: filas independientes
bien = [[0] * 3 for _ in range(3)]
bien[0][0] = 99
print("Correcto:", bien)
'''
▶ Salida:
Incorrecto: [[99, 0, 0], [99, 0, 0], [99, 0, 0]]
Correcto: [[99, 0, 0], [0, 0, 0], [0, 0, 0]]
'''

filas, cols = 2, 3
mat = [[0]*cols for _ in range(filas)]
for i in range(filas):
    for j in range(cols):
        mat[i][j] = int(input(f"mat[{i}][{j}]: "))
print("Matriz:", mat)
'''
▶ Salida:
mat[0][0]: 1
mat[0][1]: 2
...
Matriz: [[1, 2, 3], [4, 5, 6]]
'''