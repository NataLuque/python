'''
El tablero visible es una lista de 9 elementos. Cada casilla muestra ? (cubierta), . (segura) o * (mina).

tablero = ["?", "?", "?",
           "?", "?", "?",
           "?", "?", "?"]

tablero[4] = "."   # destapar la casilla del centro
print(tablero)
▶ Salida:
['?', '?', '?', '?', '.', '?', '?', '?', '?']

minas = [2, 6]

print(2 in minas)   # ¿hay mina en la posición 2?
print(4 in minas)   # ¿y en la 4?
▶ Salida:
True
False

jugador1 = {"nombre": "Jugador 1", "puntos": 0, "movimientos": []}

jugador1["puntos"] += 1
jugador1["movimientos"].append(4)
print(jugador1)
▶ Salida:
{'nombre': 'Jugador 1', 'puntos': 1, 'movimientos': [4]}

# Lo que escribe el jugador:  1 2 3 / 4 5 6 / 7 8 9
# Índice en la lista:         0 1 2 / 3 4 5 / 6 7 8

casilla = 5
pos = casilla - 1
print(pos)
▶ Salida:
4

📝 La partida en papel, paso a paso
1
Dibujo el tablero con 9 cuadritos tapados. → preparar el tablero
2
Un amigo esconde las minas sin que yo vea. → colocar las minas
3
Enseño cómo va el tablero. → mostrarlo
4
Le pregunto al jugador qué casilla quiere. → pedir la jugada
5
Reviso que la casilla exista y no esté destapada. → validar la jugada
6
Destapo la casilla y anoto el movimiento. → destapar
7
Miro si había mina debajo. → ¿hay mina?
8
Miro si todavía queda alguna casilla segura. → ¿quedan seguras?
9
Le paso el turno al otro jugador. → cambiar turno
10
Y alguien tiene que repetir todo esto hasta que termine. → el juego completo


Función	Recibe	Devuelve	Su trabajo
crear_tablero()	nada	lista de 9 "?"	Prepara el tablero visible.
colocar_minas(cantidad)	cuántas minas	lista de posiciones	Esconde las minas al azar.
mostrar_tablero(tablero)	el tablero	nada	Lo imprime en formato 3x3.
pedir_jugada(jugador, tablero)	jugador y tablero	posición válida	Pregunta hasta recibir algo correcto.
validar_jugada(pos, tablero)	posición y tablero	True o False	Revisa rango y casilla cubierta.
destapar(tablero, minas, pos, jugador)	todo lo anterior	nada	Descubre la casilla y actualiza al jugador.
hay_mina(pos, minas)	posición y minas	True o False	Dice si la casilla tiene mina.
quedan_seguras(tablero, minas)	tablero y minas	True o False	Indica si el juego puede continuar.
cambiar_turno(turno, j1, j2)	turno y jugadores	el otro jugador	Alterna quién juega.
jugar_caza_minas()	nada	nada	Une todo en el bucle principal.


Referencia rápida
SI ... ENTONCES ... SINO	if condicion: ... else: ...
MIENTRAS VERDADERO HACER	while True:
PARA CADA x EN lista	for x in lista:
SALIR DEL BUCLE	break
retornar un valor	return valor
O, Y, NO	or, and, not
es igual, es diferente	==, !=
está en la lista, no está en la lista	x in lista, x not in lista
agregar un elemento a una lista	lista.append(x)
contar cuántas veces aparece	lista.count(x)
cuántos elementos tiene	len(lista)
asignar un valor a una posición	lista[i] = valor
leer o sumar en un diccionario	dic["clave"], dic["clave"] += 1
pedir un número al usuario	int(input("mensaje"))
mostrar en pantalla	print(...)

'''