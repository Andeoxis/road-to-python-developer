peliculas = [
    {"titulo": "avatar", "minutos": 160},
    {"titulo": "coco", "minutos": 105},
    {"titulo": "shrek", "minutos": 90},
]
total = 0
for pelicula in peliculas:
    print(pelicula["titulo"], pelicula["minutos"])
    total = total + pelicula["minutos"]
print("Total de minutos:", total)
print("Promedio:", total / len(peliculas))
buscar = input("Busca una pelicula: ").lower()
for pelicula in peliculas:
    if pelicula["titulo"] == buscar:
        print(buscar, "dura", pelicula["minutos"], "minutos")