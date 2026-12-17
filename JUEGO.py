import random
def crear_tablero():
    return["?" for _ in range(9)]

def colocar_minas(cantidad):
    return random.sample(range(9), cantidad)

def mostrar_tablero(tablero):
    print()
    print(f" {tablero[0]} | {tablero[1]} | {tablero[2]}")
    print("---+---+---")
    print(f" {tablero[3]} | {tablero[4]} | {tablero[5]}")
    print("---+---+---")
    print(f" {tablero[6]} | {tablero[7]} | {tablero[8]}")
    print()

def validar_jugada(pos, tablero):
    """Valida que pos esté en rango y que la casilla siga cubierta."""
    if pos < 0 or pos > 8:
        return False
    if tablero[pos] != "?":
        return False
    return True

def hay_mina(pos, minas):
    """Retorna True si la posición está en la lista de minas."""
    return pos in minas

def pedir_jugada(jugador, tablero):
    """Pide una casilla (1-9) hasta recibir una válida."""
    while True:
        try:
            pos = int(input(f"{jugador['nombre']}, elige casilla (1-9): ")) - 1
            if validar_jugada(pos, tablero):
                return pos
            else:
                print("Casilla inválida o ya destapada. Intenta de nuevo.")
        except ValueError:
            print("Debes escribir un número entre 1 y 9.")

def destapar(tablero, minas, pos, jugador):
    """Destapa la casilla, la registra y suma punto si es segura."""
    jugador["movimientos"].append(pos)
    if hay_mina(pos, minas):
        tablero[pos] = "*"
    else:
        tablero[pos] = "."
        jugador["puntos"] += 1

def quedan_seguras(tablero, minas):
    """True si todavía hay casillas seguras sin destapar."""
    return tablero.count("?") > len(minas)

def cambiar_turno(turno_actual, jugador1, jugador2):
    """Retorna el jugador que no tiene el turno."""
    if turno_actual == jugador1:
        return jugador2
    else:
        return jugador1

def jugar_caza_minas():
    tablero = crear_tablero()
    minas = colocar_minas(2)

    jugador1 = {"nombre": "Jugador 1", "puntos": 0, "movimientos": []}
    jugador2 = {"nombre": "Jugador 2", "puntos": 0, "movimientos": []}
    turno_actual = jugador1

    print("=== CAZA DE MINAS 3x3 ===")
    print("Hay 2 minas escondidas. ¡No las pises!")
    mostrar_tablero(tablero)

    while True:
        pos = pedir_jugada(turno_actual, tablero)
        destapar(tablero, minas, pos, turno_actual)
        mostrar_tablero(tablero)

        if hay_mina(pos, minas):
            ganador = cambiar_turno(turno_actual, jugador1, jugador2)
            print(f"¡BOOM! {turno_actual['nombre']} pisó una mina.")
            print(f"¡{ganador['nombre']} gana!")
            break

        if not quedan_seguras(tablero, minas):
            print("Se destaparon todas las casillas seguras. ¡Empate!")
            break

        turno_actual = cambiar_turno(turno_actual, jugador1, jugador2)

    print("\n--- Resumen de la partida ---")
    print("Jugador 1:", jugador1)
    print("Jugador 2:", jugador2)

'''
if hay_mina(pos, minas):
    print("¡BOOM!")
    # falta break aquí
▶ Salida:
¡BOOM!
Jugador 1, elige casilla (1-9): 
Jugador 1, elige casilla (1-9): 
... (el bucle no termina nunca)


pos = input("Casilla: ")
if pos < 0 or pos > 8:
    print("fuera de rango")
❌ Error:
TypeError: '<' not supported between instances of 'str' and 'int'


pos = int(input("Casilla: "))   # falta  - 1
tablero[pos] = "."
❌ Error:
IndexError: list index out of range


if tablero[pos] = "?":
    print("casilla cubierta")
❌ Error:
SyntaxError: cannot assign to subscript here. Maybe you meant '==' instead of '='?


def validar_jugada(pos, tablero):
    if pos < 0 or pos > 8:
        return False
    if tablero[pos] != "?":
        return False
    # falta return True

print(validar_jugada(4, ["?"] * 9))
▶ Salida:
None


cambiar_turno(turno_actual, jugador1, jugador2)   # el resultado se pierde
# correcto:
turno_actual = cambiar_turno(turno_actual, jugador1, jugador2)
▶ Salida:
Jugador 1, elige casilla (1-9): 
Jugador 1, elige casilla (1-9): 
Jugador 1, elige casilla (1-9): ...

'''