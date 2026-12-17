canciones = []
for i in range(3):
    titulo = input("Cancion: ").lower()
    artista = input("Artista: ").lower()
    canciones.append({"titulo": titulo, "artista": artista})
print("\nTu playlist:")
for cancion in canciones:
    print(cancion["titulo"], "-", cancion["artista"])
buscar = input("\nBusca una cancion: ").lower()
encontrado = False
for cancion in canciones:
    if cancion["titulo"] == buscar:
        encontrado = True
print("Encontrada:", encontrado)
print("Total de canciones:", len(canciones))