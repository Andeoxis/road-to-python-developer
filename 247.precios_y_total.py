precios = {"manzana": 2, "pan": 3, "leche": 5, "huevo": 1}
compra = {}

print("Escribe 'salir' para terminar la compra")

while True:
    producto = input("¿Qué producto quieres? ").lower()

    if producto == "salir":
        break

    if producto not in precios:
        print("Ese producto no existe")
        continue

    cantidad = int(input(f"¿Cuántos {producto} quieres? "))

    if producto in compra:
        compra[producto] = compra[producto] + cantidad
    else:
        compra[producto] = cantidad

total = 0
print("\nTu compra:")
for producto, cantidad in compra.items():
    subtotal = precios[producto] * cantidad
    total = total + subtotal
    print(f"{producto}: {cantidad} x {precios[producto]} = {subtotal}")

print(f"Total a pagar: {total}")