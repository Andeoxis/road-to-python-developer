candidatos = {"ana": 0, "luis": 0, "maria": 0}
ya_votaron = set()

print("Candidatos: ana, luis, maria")
print("Escribe 'salir' para terminar")

while True:
    votante = input("\nTu nombre: ").lower()

    if votante == "salir":
        break

    if votante in ya_votaron:
        print("Ya votaste")
        continue

    voto = input("¿Por quién votas? ").lower()

    if voto not in candidatos:
        print("Ese candidato no existe")
        continue

    candidatos[voto] = candidatos[voto] + 1
    ya_votaron.add(votante)
    print("Voto registrado")

print("\nResultados:")
for candidato, votos in candidatos.items():
    print(f"{candidato}: {votos} votos")