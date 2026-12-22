recetas = []
for i in range(3):
    nombre = input("Receta: ").lower()
    minutos = int(input("Minutos: "))
    recetas.append({"nombre": nombre, "minutos": minutos})
total = 0
rapida = recetas[0]
for receta in recetas:
    print(receta["nombre"], receta["minutos"])
    total = total + receta["minutos"]
    if receta["minutos"] < rapida["minutos"]:
        rapida = receta
print("Total de minutos:", total)
print("Receta mas rapida:", rapida["nombre"])
print("Tiempo menor:", rapida["minutos"])