carrito = [
    {"producto": "Pan", "precio": 5, "cantidad": 2},
    {"producto": "Leche", "precio": 12, "cantidad": 1},
    {"producto": "Huevos", "precio": 18, "cantidad": 1},
]

print("=== CARRITO ===")
total = 0
for item in carrito:
    subtotal = item["precio"] * item["cantidad"]
    total += subtotal
    print(f"{item['producto']} x{item['cantidad']} = ${subtotal}")
print(f"Total: ${total}")

producto = input("\nAgregar producto: ")
precio = int(input("Precio: "))
cantidad = int(input("Cantidad: "))
carrito.append({"producto": producto, "precio": precio, "cantidad": cantidad})

print("\nCarrito final:")
total_final = 0
for item in carrito:
    subtotal = item["precio"] * item["cantidad"]
    total_final += subtotal
    print(f"{item['producto']} x{item['cantidad']} = ${subtotal}")
print(f"Total a pagar: ${total_final}")

if total_final > 100:
    print("Tienes descuento del 10%!")
    print(f"Con descuento: ${total_final * 0.9}")