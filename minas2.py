def sumar_punto(jugador):
    jugador["puntos"] += 1

ana = {"puntos": 0}
sumar_punto(ana)   # llamar la función
sumar_punto(ana)   # y otra vez
print(ana["puntos"])

minas = [2, 6]
tablero = ["?"] * 9
pos = 2
if pos in minas:
    tablero[pos] = "*"
else:
    tablero[pos] = "."
print(tablero)

turno = 1
while True:
    print("Turno", turno)
    if turno == 3:
        break
    turno += 1

minas = [2, 6]
for m in minas:
    print("Hay mina en la posición", m)

for n in [1, 2, 3, 4]:
    if n == 3:
        break          # sale del for
    print("n vale", n)
print("fuera del ciclo")

def doble(x):
    return x * 2       # sale de la función
    print("esto nunca se ejecuta")

print(doble(4))
'''
▶ Salida:
n vale 1
n vale 2
fuera del ciclo
8
'''
pos = 9
tablero = ["?"] * 9
print(pos < 0 or pos > 8)        # alguna es verdadera
print(pos >= 0 and pos <= 8)     # deben ser verdaderas las dos
print(not (pos < 0 or pos > 8))  # invierte el resultado
print(tablero[0] == "?", tablero[0] != "?")
'''
▶ Salida:
True
False
False
True False
'''

minas = [2, 6]
print(2 in minas)
print(4 in minas)
print(4 not in minas)
print("?" not in [".", "*", "."])
'''
▶ Salida:
True
False
True
True
'''

tablero = ["?"] * 9
tablero[4] = "."              # cambiar una posición
movimientos = []
movimientos.append(4)         # agregar al final
movimientos.append(0)
print(tablero.count("?"))     # cuántas "?" quedan
print(len(movimientos))       # cuántos elementos tiene
print(movimientos)
'''
▶ Salida:
8
2
[4, 0]
'''

jugador = {"nombre": "Ana", "puntos": 0, "movimientos": []}
print(jugador["nombre"])            # leer un dato
jugador["puntos"] += 1              # sumar
jugador["movimientos"].append(4)    # usar la lista de adentro
print(jugador)
'''
▶ Salida:
Ana
{'nombre': 'Ana', 'puntos': 1, 'movimientos': [4]}
'''