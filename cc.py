frutas = ["manzana", "pera", "uva"]
for fruta in frutas:
    print(fruta)
'''
▶ Salida:
manzana
pera
uva
'''

frutas = ["manzana", "pera", "uva"]
for i, fruta in enumerate(frutas):
    print(i, "->", fruta)
'''
▶ Salida:
0 -> manzana
1 -> pera
2 -> uva
'''

persona = {"nombre": "Ana", "edad": 25}
for clave in persona:
    print(clave)
'''
▶ Salida:
nombre
edad
'''

persona = {"nombre": "Ana", "edad": 25, "ciudad": "Bogota"}
for clave, valor in persona.items():
    print(f"{clave}: {valor}")
'''
▶ Salida:
nombre: Ana
edad: 25
ciudad: Bogota
'''

materias = {
    "matematicas": [4.5, 3.8, 4.0],
    "fisica": [3.5, 4.2]
}
for materia, notas in materias.items():
    prom = sum(notas) / len(notas)
    print(materia, "-> promedio:", round(prom, 2))
'''
▶ Salida:
matematicas -> promedio: 4.1
fisica -> promedio: 3.85
'''