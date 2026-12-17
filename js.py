def saludar(nombre):
    mensaje = "Hola, " + nombre + "!"
    return mensaje

# Llamar la función
resultado = saludar("Ana")
print(resultado)

# Llamarla varias veces
print(saludar("Luis"))
print(saludar("Sofía"))

def separador():
    print("=" * 30)

separador()
print("Título del programa")
separador()
'''
▶ Salida:
==============================
Título del programa
==============================
'''

def saludar(nombre):
    print("Hola,", nombre + "!")

saludar("Ana")
saludar("Luis")
'''
▶ Salida:
Hola, Ana!
Hola, Luis!
'''

def pedir_nombre():
    nombre = input("Ingresa tu nombre: ")
    return nombre.upper()

n = pedir_nombre()
print("Bienvenido,", n)
'''
▶ Salida:
Ingresa tu nombre: ana
Bienvenido, ANA
'''

def calcular_promedio(notas):
    return sum(notas) / len(notas)

mis_notas = [4.5, 3.8, 4.0, 4.2]
prom = calcular_promedio(mis_notas)
print(f"Tu promedio es: {prom:.2f}")
'''
▶ Salida:
Tu promedio es: 4.12
'''