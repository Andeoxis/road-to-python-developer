juegos = []
for i in range(3):
    nombre = input("Videojuego: ").lower()
    puntos = int(input("Puntos: "))
    juegos.append({"nombre": nombre, "puntos": puntos})
total = 0
for juego in juegos:
    print(juego["nombre"], juego["puntos"])
    total = total + juego["puntos"]
print("Total de puntos:", total)
mejor = juegos[0]
for juego in juegos:
    if juego["puntos"] > mejor["puntos"]:
        mejor = juego
print("Mejor juego:", mejor["nombre"], mejor["puntos"])