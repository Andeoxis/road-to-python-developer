mascotas = []
for i in range(3):
    nombre = input("Mascota: ").lower()
    edad = int(input("Edad: "))
    mascotas.append({"nombre": nombre, "edad": edad})
mayores = 0
for mascota in mascotas:
    print(mascota["nombre"], mascota["edad"])
    if mascota["edad"] > 5:
        mayores = mayores + 1
print("Mascotas mayores de 5:", mayores)
buscar = input("Busca una mascota: ").lower()
for mascota in mascotas:
    if mascota["nombre"] == buscar:
        print("Edad de", buscar, ":", mascota["edad"])