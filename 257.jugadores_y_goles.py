jugadores = [
    {"nombre": "ana", "goles": 5},
    {"nombre": "luis", "goles": 8},
    {"nombre": "maria", "goles": 3},
]
total = 0
mejor = jugadores[0]
for jugador in jugadores:
    print(jugador["nombre"], jugador["goles"])
    total = total + jugador["goles"]
    if jugador["goles"] > mejor["goles"]:
        mejor = jugador
print("Total de goles:", total)
print("Goleador:", mejor["nombre"])
print("Goles del goleador:", mejor["goles"])