persona = {"nombre": "Ana", "edad": 25, "ciudad": "Bogota"}
print(persona.keys())
for clave in persona.keys():
    print(clave)
'''
▶ Salida:
dict_keys(['nombre', 'edad', 'ciudad'])
nombre
edad
ciudad
'''

persona = {"nombre": "Ana", "edad": 25, "ciudad": "Bogota"}
for valor in persona.values():
    print(valor)
'''
▶ Salida:
Ana
25
Bogota
'''

persona = {"nombre": "Ana", "edad": 25, "ciudad": "Bogota"}
for clave, valor in persona.items():
    print(clave, "->", valor)
'''
▶ Salida:
nombre -> Ana
edad -> 25
ciudad -> Bogota
'''

d = {"a": 1, "b": 2}
d.update({"b": 99, "c": 3})
print(d)
'''
▶ Salida:
{'a': 1, 'b': 99, 'c': 3}
'''

config = {"modo": "oscuro"}
config.setdefault("idioma", "es")    # no existe: crea
config.setdefault("modo", "claro")   # existe: no cambia
print(config)
'''
▶ Salida:
{'modo': 'oscuro', 'idioma': 'es'}
'''

d = {"a": 1, "b": 2, "c": 3}
val = d.pop("b")
print("Quitado:", val, "Dict:", d)
d.clear()
print("Vacio:", d)
'''
▶ Salida:
Quitado: 2 Dict: {'a': 1, 'c': 3}
Vacio: {}
'''