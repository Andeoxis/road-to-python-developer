empleados = [
    {"nombre": "ana", "sueldo": 3000},
    {"nombre": "luis", "sueldo": 2500},
    {"nombre": "maria", "sueldo": 3500},
]
total = 0
mayor = empleados[0]
for empleado in empleados:
    print(empleado["nombre"], empleado["sueldo"])
    total = total + empleado["sueldo"]
    if empleado["sueldo"] > mayor["sueldo"]:
        mayor = empleado
print("Total en sueldos:", total)
print("Promedio:", total / len(empleados))
print("Sueldo mayor:", mayor["nombre"], mayor["sueldo"])