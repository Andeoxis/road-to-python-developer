autos = [
    {"marca": "toyota", "velocidad": 180},
    {"marca": "ford", "velocidad": 200},
    {"marca": "kia", "velocidad": 170},
]
rapidos = 0
for auto in autos:
    print(auto["marca"], auto["velocidad"])
    if auto["velocidad"] >= 180:
        rapidos = rapidos + 1
print("Autos rapidos:", rapidos)
buscar = input("Busca una marca: ").lower()
for auto in autos:
    if auto["marca"] == buscar:
        print(buscar, "llega a", auto["velocidad"])