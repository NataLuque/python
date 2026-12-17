# Diccionario básico: clave: valor
persona = {"nombre": "Ana", "edad": 25, "ciudad": "Bogota"}

# Acceso por clave
print(persona["nombre"])  # Ana
print(persona["edad"])    # 25

# Diccionario vacío
vacio = {}
'''
▶ Salida:
Ana
25
'''

persona = {"nombre": "Ana", "edad": 25, "ciudad": "Bogota"}
print(persona["nombre"])
print(persona["edad"])
'''
▶ Salida:
Ana
25
'''

persona = {"nombre": "Ana", "edad": 25}
print(persona.get("nombre"))                 # existe
print(persona.get("correo"))                 # no existe
print(persona.get("correo", "sin correo"))
'''
▶ Salida:
Ana
None
sin correo
'''

persona = {"nombre": "Ana", "edad": 25}
persona["correo"] = "ana@ejemplo.com"
print(persona)
'''
▶ Salida:
{'nombre': 'Ana', 'edad': 25, 'correo': 'ana@ejemplo.com'}
'''

persona = {"nombre": "Ana", "edad": 25}
persona["edad"] = 26  # actualizar
print(persona)
'''
▶ Salida:
{'nombre': 'Ana', 'edad': 26}
'''

persona = {"nombre": "Ana", "edad": 25, "ciudad": "Bogota"}
del persona["ciudad"]
print(persona)
'''
▶ Salida:
{'nombre': 'Ana', 'edad': 25}
'''

persona = {"nombre": "Ana", "edad": 25, "ciudad": "Bogota"}
ciudad = persona.pop("ciudad")
print("Quitado:", ciudad)
print("Dict:", persona)
'''
▶ Salida:
Quitado: Bogota
Dict: {'nombre': 'Ana', 'edad': 25}
'''