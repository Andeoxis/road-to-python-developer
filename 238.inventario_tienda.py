inventario = [
    {"nombre": "laptop", "precio": 3500, "stock": 5},
    {"nombre": "mouse", "precio": 120, "stock": 20},
    {"nombre": "teclado", "precio": 250, "stock": 15},
]

for p in inventario:
    print(f"{p['nombre']} - ${p['precio']} - stock: {p['stock']}")

nombre = input("\nNuevo producto: ")
precio = int(input("Precio: "))
stock = int(input("Stock: "))
inventario.append({"nombre": nombre, "precio": precio, "stock": stock})

print("\nInventario actualizado:")
total = 0
for p in inventario:
    subtotal = p["precio"] * p["stock"]
    total += subtotal
    print(f"{p['nombre']}: ${subtotal}")
print(f"Valor total: ${total}")

buscar = input("\nBuscar: ")
for p in inventario:
    if p["nombre"] == buscar:
        print(f"Encontrado: {p}")
        break
else:
    print("No existe")